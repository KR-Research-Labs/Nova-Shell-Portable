"""Offline smoke tests for the unpacked distribution. No network calls or downloads."""
from __future__ import annotations

import importlib
from pathlib import Path
import platform
import sys
import traceback

ROOT = Path(__file__).resolve().parent


def check_runtime() -> None:
    print(sys.executable, sys.version, platform.machine())
    if sys.platform != "win32" or sys.maxsize < 2**32 or sys.version_info[:3] != (3, 12, 10):
        raise RuntimeError("Python 3.12.10 x64 für Windows erwartet")
    if Path(sys.prefix).resolve() != ROOT / "runtime":
        raise RuntimeError("Falsche Python-Umgebung")


def check_storage() -> None:
    from portable_data import DATA, MEMORY, validate
    from nova_shell import NovaAtheriaRuntime, NovaVectorMemory
    validate()
    core = NovaAtheriaRuntime({}, ROOT)
    for file in (core.training_store_path, core.evolution_state_path, NovaVectorMemory.DEFAULT_PATH):
        if file.resolve().parent != ROOT / "userdata" / ".nova_shell_memory":
            raise RuntimeError(f"Speicher ausserhalb des Pakets: {file}")
    print("Portable Daten", DATA)


def check_torch() -> None:
    import torch

    values = torch.tensor([6, 7], device="cpu")
    if values.prod().item() != 42 or torch.version.cuda is not None:
        raise RuntimeError("Torch-CPU-Test fehlgeschlagen")
    print("Torch", torch.__version__, "CPU 6 x 7 = 42")


def check_atheria() -> None:
    from nova.runtime.atheria_bridge import load_market_future_projection, load_information_einstein_like
    sys.path.insert(0, str(ROOT / "Atheria"))
    try:
        import atheria_core
        if not hasattr(atheria_core, "AtheriaCore"):
            raise ImportError("AtheriaCore fehlt")
        load_market_future_projection()
        load_information_einstein_like()
    finally:
        sys.path.pop(0)


def check_cpp(wasm: bool = False) -> None:
    from nova_shell import CppEngine
    engine = CppEngine()
    run = engine.compile_to_wasm_and_run if wasm else engine.compile_and_run
    result = run('#include <iostream>\nint main(){std::cout << 6 * 7 << std::endl;return 0;}')
    if result.error or result.output.strip() != "42":
        raise RuntimeError(result.error or repr(result.output))


def check_arrow() -> None:
    import pyarrow as pa
    if pa.array([6, 7]).to_pylist() != [6, 7]:
        raise RuntimeError("Arrow-Array fehlerhaft")


def check_opencl() -> None:
    import pyopencl as cl
    try:
        devices = [d.name for p in cl.get_platforms() for d in p.get_devices()]
        print("OpenCL:", devices or "kein Gerät verfügbar")
    except cl.Error as exc:
        print("Optionaler OpenCL-Treiber nicht verfügbar:", exc)


def main() -> int:
    from portable_r3_test import check as check_r3
    from portable_r4_test import check as check_r4
    from portable_r5_test import check as check_r5
    from portable_r6_test import check as check_r6
    from portable_r7_test import check as check_r7
    from portable_r8_test import check as check_r8
    from portable_goals_test import check as check_goals
    from portable_r12_test import check as check_r12
    from portable_r11_test import check as check_r11
    from portable_r10_test import check as check_r10
    from portable_r9_test import check as check_r9
    from portable_paste_test import check as check_paste
    tests = {
        "Windows x64": check_runtime, "Speicherpfade": check_storage, "Torch CPU": check_torch, "Atheria": check_atheria,
        "R3 Atheria und Mycelia": check_r3,
        "R4 Kontext und Feedback": check_r4,
        "R5 Kontext und Transfer": check_r5,
        "R6 Fakten und Eingabe": check_r6,
        "R7 Eigenschaften und Zeitvergleich": check_r7,
        "R8 Klassen, Mengen und Einheiten": check_r8,
        "R9 Ableitungen und Hypothesen": check_r9,
        "R9a Gemischte Eingabe": check_paste,
        "R10 Modellwahl und Gegenproben": check_r10,
        "R10 Abnahme 17 Ziele": check_goals,
        "R11 Potenzgruppen": check_r11,
        "R12 Dimensionsanalyse": check_r12,
        "Arrow": check_arrow, "OpenCL-Import": check_opencl, "C++20": check_cpp,
        "C++20 nach WASI und Wasmtime": lambda: check_cpp(True),
    }
    for module in ("numpy", "yaml", "psutil", "wasmtime", "pypdf", "watchdog"):
        tests[module] = lambda name=module: importlib.import_module(name)
    failed = []
    for name, run in tests.items():
        try:
            run()
            print("[OK]", name, flush=True)
        except Exception:
            failed.append(name)
            print("[FEHLER]", name, flush=True)
            traceback.print_exc()
    print("Fehlgeschlagene Prüfungen:", failed or "keine")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
