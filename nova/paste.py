"""Line-preserving input for the interactive Nova Shell."""
from __future__ import annotations

import os
import re
import time
from collections import deque


def clipboard_text() -> str:
    """Read Unicode text only on an explicit paste command. No subprocess."""
    if os.name != "nt":
        raise ValueError("Unter Windows 'paste' verwenden, sonst 'paste text' für Blockeingabe.")
    import ctypes as c
    from ctypes import wintypes as w

    user = c.WinDLL("user32", use_last_error=True)
    kernel = c.WinDLL("kernel32", use_last_error=True)
    user.OpenClipboard.argtypes = [w.HWND]
    user.GetClipboardData.argtypes = [w.UINT]
    user.GetClipboardData.restype = w.HANDLE
    kernel.GlobalLock.argtypes = [w.HANDLE]
    kernel.GlobalLock.restype = c.c_void_p
    kernel.GlobalUnlock.argtypes = [w.HANDLE]
    kernel.GlobalSize.argtypes = [w.HANDLE]
    kernel.GlobalSize.restype = c.c_size_t
    for _ in range(10):
        if user.OpenClipboard(None):
            break
        time.sleep(0.02)
    else:
        raise OSError("Zwischenablage wird gerade verwendet.")
    try:
        handle = user.GetClipboardData(13)  # CF_UNICODETEXT
        if not handle:
            raise ValueError("Kein Unicode-Text in der Windows-Zwischenablage.")
        size = kernel.GlobalSize(handle)
        if not 2 <= size <= 2_097_152:
            raise ValueError("Leere oder zu große Zwischenablage (max. 2 MiB).")
        pointer = kernel.GlobalLock(handle)
        if not pointer:
            raise c.WinError(c.get_last_error())
        try:
            return c.wstring_at(pointer, size // 2).partition("\0")[0]
        finally:
            kernel.GlobalUnlock(handle)
    finally:
        user.CloseClipboard()


# Some console hosts discard line breaks before Python gets to see them.
# Recover only adjacent read-only Atheria requests. Never split arbitrary
# commands, quoted text, Python code or shell pipelines on guessed boundaries.
_JOINED = re.compile(r"(?<=[?？!])\s*(?=atheria\s+(?:chat|search|explain|derive|facts|history)\s+)", re.I)


def separate(line: str) -> list[str]:
    if not re.match(r"^\s*atheria\s+(chat|search|explain|derive|facts|history)\s+", line, re.I):
        return [line]
    if any(marker in line for marker in ('"', "'", "|", "`")):
        return [line]
    return _JOINED.split(line)


def commands(text: str) -> list[str]:
    result = []
    for line in text.lstrip("\ufeff").splitlines():
        if not line.strip():
            continue
        if any(ord(ch) < 32 and ch != "\t" for ch in line):
            raise ValueError("Steuerzeichen im eingefügten Text.")
        if line.startswith((" ", "\t")) and result and result[-1].startswith(("py ", "python ")):
            result[-1] += "\n" + line.rstrip()
        else:
            result.extend(separate(line.strip()))
    if len(result) > 500:
        raise ValueError("Höchstens 500 Befehle pro Block.")
    return result


class PasteQueue:
    def __init__(self):
        self.pending = deque()
        self.run_all = False

    def clear(self):
        self.pending.clear()
        self.run_all = False

    def read(self, prompt: str) -> str:
        if not self.pending:
            self.run_all = False
            line = input(prompt).rstrip()
            mode = line.strip().lower()
            if mode == "paste":
                batch = commands(clipboard_text())
            elif mode == "paste text":
                print("Block einfügen, danach eine eigene Zeile mit .end eingeben.")
                lines = []
                while (part := input("")) != ".end":
                    lines.append(part)
                batch = commands("\n".join(lines))
            elif "\n" in line or "\r" in line:
                batch = commands(line)
            else:
                batch = separate(line)
                if len(batch) == 1:
                    return line
            if not batch:
                return ""
            print(f"{len(batch)} Befehle erkannt:")
            for i, item in enumerate(batch, 1):
                print(f"{i:3}  {item}")
            self.pending.extend(batch)
        if not self.run_all:
            choice = input(f"[{len(self.pending)} offen] Enter = nächster, alle = Rest, q = abbrechen > ").strip().lower()
            if choice in {"q", "abbrechen"}:
                self.clear()
                return ""
            if choice not in {"", "alle"}:
                print("Bitte Enter, alle oder q eingeben.")
                return ""
            self.run_all = choice == "alle"
        item = self.pending.popleft()
        print(prompt + item)
        return item
