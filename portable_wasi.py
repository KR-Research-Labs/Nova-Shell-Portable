"""Local wasm32-wasi C++20 build with Zig's clang and LLD frontends."""
from pathlib import Path
import subprocess


def compile_wasi(source: Path, destination: Path, zig: Path, sdk: Path) -> subprocess.CompletedProcess[str]:
    headers = sdk / "include"
    libs = sdk / "lib"
    obj = destination.with_suffix(".o")
    commands = [
        [zig, "cc", "-target", "wasm32-wasi", "-std=c++20", "-O2",
         "-fno-exceptions", "-nostdinc", "-nostdinc++",
         "-I", headers / "c++/v1", "-I", zig.parent / "lib/include", "-I", headers,
         "-c", source, "-o", obj],
        [zig, "wasm-ld", libs / "crt1-command.o", obj, libs / "libc++.a",
         libs / "libc++abi.a", libs / "libc.a", libs / "libclang_rt.builtins-wasm32.a",
         "-o", destination],
    ]
    for command in commands:
        result = subprocess.run([str(token) for token in command], cwd=destination.parent,
                                capture_output=True, text=True, encoding="utf-8", errors="replace")
        if result.returncode:
            return result
    return result
