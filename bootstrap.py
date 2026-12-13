"""Start Nova from the extracted sources without installing into system Python."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent
ENV = ROOT / ".nova-venv"
PYTHON = ENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
GROUPS = ("observability", "guard", "arrow", "wasm", "atheria", "gpu")
CHECK = """import torch, psutil, yaml, numpy, pyarrow, wasmtime, pyopencl
import sys
sys.path.insert(0, "Atheria")
import atheria_core
from nova.runtime.atheria_bridge import load_market_future_projection, load_information_einstein_like
load_market_future_projection()
load_information_einstein_like()
assert torch.tensor([6, 7]).prod().item() == 42
print("Nova bereit. Python", __import__('sys').version.split()[0], "Torch", torch.__version__)
"""


def requirements() -> list[str]:
    with (ROOT / "pyproject.toml").open("rb") as stream:
        extras = tomllib.load(stream)["project"]["optional-dependencies"]
    return list(dict.fromkeys(item for group in GROUPS for item in extras[group]))


def verify(python: Path) -> None:
    subprocess.run([str(python), "-s", "-c", CHECK], cwd=ROOT, check=True)


def install_dependencies(python: Path, packages: list[str], target: Path | None = None) -> None:
    pip = [str(python), "-I", "-m", "pip", "--disable-pip-version-check"]
    install = [*pip, "install", "--only-binary=:all:"]
    if target is not None:
        install.extend(["--target", str(target), "--no-compile"])
    if sys.platform not in {"linux", "win32"}:
        subprocess.run([*install, *packages], check=True)
        return
    # Resolve Torch from its CPU index only. Resolve its dependencies from PyPI.
    with tempfile.TemporaryDirectory(prefix="nova-torch-") as directory:
        torch = next(item for item in packages if item.startswith("torch>="))
        subprocess.run([*pip, "download", "--no-deps", "--only-binary=:all:",
                        "--index-url", "https://download.pytorch.org/whl/cpu",
                        "--dest", directory, torch], check=True)
        wheels = list(Path(directory).glob("torch-*.whl"))
        if len(wheels) != 1:
            raise OSError("Kein eindeutiges CPU-Torch-Paket gefunden.")
        wheel = wheels[0]
        subprocess.run([*install, str(wheel), *(item for item in packages if item != torch)], check=True)


def setup(*, repair: bool = False) -> Path:
    packages = requirements()
    signature = hashlib.sha256(repr((packages, sys.version_info[:2], str(ROOT), CHECK)).encode()).hexdigest()
    marker = ENV / "nova-ready.txt"
    if not repair and PYTHON.exists() and marker.is_file() and marker.read_text() == signature:
        return PYTHON

    print("Ersteinrichtung mit CPU-Torch. Der Download kann mehrere Minuten dauern.", flush=True)
    subprocess.run([sys.executable, "-I", "-m", "venv", str(ENV)], check=True)
    marker.unlink(missing_ok=True)
    install_dependencies(PYTHON, packages)
    subprocess.run([str(PYTHON), "-I", "-m", "pip", "check"], check=True)
    verify(PYTHON)
    marker.write_text(signature)
    return PYTHON


def main(args: list[str]) -> int:
    os.chdir(ROOT)
    os.environ.pop("PYTHONHOME", None)
    os.environ.pop("PYTHONPATH", None)
    os.environ["PYTHONUTF8"] = "1"
    if sys.version_info < (3, 12):
        print("Python 3.12 oder neuer erforderlich.", file=sys.stderr)
        return 1
    portable = args[:1] == ["--portable"]
    if portable:
        args = args[1:]
    core = args[:1] == ["--core"]
    if core:
        args = args[1:]
    try:
        if args == ["--repair"]:
            if portable or core:
                print("Bitte das vollstaendige Paket neu entpacken.", file=sys.stderr)
                return 1
            setup(repair=True)
            return 0
        python = Path(sys.executable) if portable or core else setup()
        if args == ["--check"]:
            if not core:
                verify(python)
            args = ["--no-plugins", "-c", "py print(6 * 7)"]
        return subprocess.call([str(python), "-s", "-m", "nova_shell", *args], cwd=ROOT)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Nova-Start fehlgeschlagen ({exc}). Internet, Schreibrechte und Speicherplatz prüfen.", file=sys.stderr)
        print("Basisstart ohne Paketdownload mit --core. Details in START.md.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
