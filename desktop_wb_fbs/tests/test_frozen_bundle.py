# -*- coding: utf-8 -*-
"""Packaged Windows exe: fonts, sticker child process, no pip."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from app import paths
from app import runtime_deps as rd
from app.services import sticker_png_isolated
from app.ui import fonts


class BundledDirTest(unittest.TestCase):
    def test_source_run_uses_program_folder(self) -> None:
        self.assertFalse(getattr(sys, "frozen", False))
        self.assertEqual(paths.bundled_dir(), Path(paths.__file__).resolve().parent.parent)
        self.assertTrue((fonts._FONTS_DIR / "Inter-Regular.ttf").is_file())

    def test_frozen_uses_meipass(self) -> None:
        fake = Path("/tmp/feedpilot-meipass")
        with patch.object(sys, "frozen", True, create=True), patch.object(
            sys, "_MEIPASS", str(fake), create=True
        ):
            self.assertEqual(paths.bundled_dir(), fake)


class StickerJobCommandTest(unittest.TestCase):
    def test_source_child_uses_python_c(self) -> None:
        cmd = sticker_png_isolated.sticker_job_command("/tmp/job.json", "/tmp/out.json")
        self.assertEqual(cmd[0], sys.executable)
        self.assertEqual(cmd[1], "-c")
        self.assertIn("run_job_file", cmd[2])

    def test_frozen_child_relaunches_exe(self) -> None:
        with patch.object(sys, "frozen", True, create=True):
            cmd = sticker_png_isolated.sticker_job_command(
                "C:\\app\\job.json", "C:\\app\\out.json"
            )
        self.assertEqual(
            cmd,
            [
                sys.executable,
                "--feedpilot-sticker-job",
                "C:\\app\\job.json",
                "C:\\app\\out.json",
            ],
        )


class FrozenRuntimeDepsTest(unittest.TestCase):
    def test_frozen_skips_pip(self) -> None:
        with patch.object(sys, "frozen", True, create=True):
            with patch.object(rd, "pip_install") as install:
                with patch.object(
                    rd,
                    "missing_soft_deps",
                    return_value=[("pymupdf", "pymupdf>=1.24.0")],
                ):
                    self.assertEqual(rd.ensure_runtime_deps(), [])
                    install.assert_not_called()


if __name__ == "__main__":
    unittest.main()
