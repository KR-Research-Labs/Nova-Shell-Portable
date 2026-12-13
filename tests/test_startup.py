"""Portable developer launch and explicit capability checks."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import bootstrap
from nova.runtime.predictive import PredictiveEngineShifter


class StartupTests(unittest.TestCase):
    def test_from_another_working_directory(self):
        with tempfile.TemporaryDirectory(prefix="nova start ") as cwd:
            result = subprocess.run(
                [sys.executable, "-I", str(bootstrap.ROOT / "bootstrap.py"), "--core", "--check"],
                cwd=cwd, text=True, capture_output=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("42", result.stdout.splitlines())

    def test_dependencies_match_source_profile(self):
        packages = bootstrap.requirements()
        self.assertEqual(len(packages), len(set(packages)))
        self.assertTrue(any(item.startswith("torch>=") for item in packages))
        self.assertTrue((bootstrap.ROOT / "Atheria" / "atheria_core.py").is_file())

    def test_heuristic_path_does_not_claim_a_projection(self):
        with tempfile.TemporaryDirectory() as folder:
            predictor = PredictiveEngineShifter(Path(folder))
            with patch("nova.runtime.predictive.load_market_future_projection", side_effect=ImportError("torch")) as load:
                self.assertEqual(predictor.forecast()["status"], "insufficient_history")
                load.assert_not_called()
                with patch.object(predictor, "recent_events", return_value=[None] * 8):
                    result = predictor.recommend_engine("synth", "1 + 1", mesh_available=False, gpu_available=False)
                self.assertEqual(result["forecast"]["status"], "unavailable")
                self.assertNotIn("projection", result["forecast"])
                self.assertIn("heuristics only", " ".join(result["reasons"]))

    def test_incomplete_setup_never_marks_ready(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(bootstrap, "ENV", Path(folder)), \
                patch.object(bootstrap.subprocess, "run"), patch.object(bootstrap, "install_dependencies"), patch.object(bootstrap, "verify", side_effect=OSError):
            with self.assertRaises(OSError):
                bootstrap.setup()
            self.assertFalse((Path(folder) / "nova-ready.txt").exists())
