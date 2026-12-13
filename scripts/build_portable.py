"""Build the offline Windows x64 ZIP from a clean Git revision."""
from __future__ import annotations

import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bootstrap


def build(work: Path) -> Path:
    source = work / "sources.zip"
    subprocess.run(["git", "archive", "--format=zip", "-o", str(source), "HEAD"], cwd=ROOT, check=True)
    stage = work / "Nova-shell"
    with zipfile.ZipFile(source) as archive:
        archive.extractall(stage)

    # A standalone interpreter can be relocated. A venv would retain host paths.
    managed = work / "python-build"
    subprocess.run(["uv", "python", "install", "3.12", "--no-bin", "--install-dir", str(managed)], check=True)
    interpreter, = managed.glob("cpython-3.12.*/python.exe")
    runtime = stage / "runtime"
    shutil.move(interpreter.parent, runtime)
    python = runtime / "python.exe"
    site = runtime / "Lib" / "site-packages"
    bootstrap.install_dependencies(Path(sys.executable), bootstrap.requirements(), site)
    subprocess.run([str(python), "-I", "-c",
                    "import sys,pathlib; assert pathlib.Path(sys.prefix).resolve()==pathlib.Path('runtime').resolve()"],
                   cwd=stage, check=True)
    subprocess.run([sys.executable, "-I", "-m", "pip", "--python", str(python), "check"], cwd=stage, check=True)
    package = work / "Nova-shell-Windows-x64-Offline.zip"
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED, compresslevel=5) as archive:
        for path in stage.rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, path.relative_to(work))
    # Test the actual archive after relocation, without the original interpreter tree.
    shutil.rmtree(stage)
    check = work / "Test mit Leerzeichen"
    with zipfile.ZipFile(package) as archive:
        archive.extractall(check)
    for args in ("--check", "--version", '-c "ns.check morning_briefing.ns"'):
        subprocess.run(["cmd.exe", "/d", "/c", "Nova-shell\\START.cmd " + args], cwd=check, check=True)
    return package


def main() -> None:
    if sys.platform != "win32" or sys.version_info[:2] != (3, 12) or sys.maxsize < 2**32:
        raise SystemExit("Windows x64 und Python 3.12 x64 erforderlich.")
    if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT):
        raise SystemExit("Bitte Änderungen an versionierten Dateien vor dem Build committen.")
    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="nova-") as work:
        package = build(Path(work))
        with package.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        shutil.copyfile(package, destination / package.name)
        (destination / "SHA256SUMS.txt").write_text(f"{digest}  {package.name}\n", encoding="ascii")


if __name__ == "__main__":
    main()
