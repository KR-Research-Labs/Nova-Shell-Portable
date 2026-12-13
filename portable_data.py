"""Portable per-installation storage. The Windows profile is used only for explicit import."""
from pathlib import Path
import json
import shutil
import tempfile

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "userdata"
MEMORY = DATA / ".nova_shell_memory"
LENS = DATA / ".nova_lens"


def validate() -> None:
    for folder in (DATA, MEMORY, LENS, DATA / "cache", DATA / "logs", DATA / "config"):
        if not folder.resolve().is_relative_to(ROOT) or folder.is_symlink() or folder.is_junction():
            raise ValueError(f"Externer Datenpfad: {folder}")
        folder.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=DATA):
        pass


def migrate(source: Path) -> None:
    """Copy a closed legacy profile into a new installation, never merge states."""
    if not source.is_dir():
        raise FileNotFoundError(f"Kein alter Speicher in {source}")
    if MEMORY.exists() and any(MEMORY.iterdir()):
        raise FileExistsError("Zielspeicher belegt. Frisch entpackten Ordner verwenden.")
    if DATA.resolve().is_relative_to(source.resolve()):
        raise ValueError("Ziel liegt im Quellordner.")
    for item in (source, *source.rglob("*")):
        if item.is_symlink() or item.is_junction():
            raise ValueError(f"Verknüpfung im alten Speicher: {item}")
    validate()
    with tempfile.TemporaryDirectory(dir=DATA) as staging:
        copy = Path(staging) / "memory"
        shutil.copytree(source, copy)
        training = copy / "atheria_training.json"
        if training.exists():
            rows = json.loads(training.read_text(encoding="utf-8-sig"))
            if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
                raise ValueError("Ungültige Trainingsdatei")
        MEMORY.rmdir()  # succeeds only if still empty
        copy.rename(MEMORY)


if __name__ == "__main__":
    import sys
    try:
        if sys.argv[1:] == ["--import"]:
            old = Path.home() / ".nova_shell_memory"
            print(f"Quelle: {old}\nZiel: {MEMORY}")
            if input("Alle Nova-Fenster schliessen. Speicher kopieren? JA eingeben: ") != "JA":
                raise SystemExit("Abgebrochen.")
            migrate(old)
            print("Import abgeschlossen. Quelle unverändert.")
        else:
            validate()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Portabler Speicher: {error}") from error
