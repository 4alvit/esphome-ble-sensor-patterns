"""Fail closed before pip on hosts excluded from the compiler support policy."""

import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "compiler_install", Path(__file__).parents[1] / "scripts/install-esphome.py"
)
INSTALLER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INSTALLER)


class CompilerInstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.marker_directory = self.temp.name

    def test_unsupported_hosts_never_invoke_pip(self):
        for host, implementation, version in (
            ("darwin", "CPython", (3, 12)),
            ("win32", "CPython", (3, 12)),
            ("linux", "PyPy", (3, 12)),
            ("linux", "CPython", (3, 11)),
            ("linux", "CPython", (3, 13)),
        ):
            with (
                self.subTest(host=host, implementation=implementation, version=version),
                patch.object(INSTALLER.sys, "platform", host),
                patch.object(INSTALLER.sys, "version_info", version),
                patch.object(INSTALLER.platform, "python_implementation", return_value=implementation),
                patch.object(INSTALLER.subprocess, "run") as run,
            ):
                with self.assertRaises(SystemExit):
                    INSTALLER.main()
                run.assert_not_called()

    def test_interpreter_without_pip_never_invokes_pip(self):
        with (
            patch.object(INSTALLER.sys, "platform", "linux"),
            patch.object(INSTALLER.sys, "version_info", (3, 12)),
            patch.object(INSTALLER.platform, "python_implementation", return_value="CPython"),
            patch.object(INSTALLER.importlib.util, "find_spec", return_value=None),
            patch.object(INSTALLER.subprocess, "run") as run,
        ):
            with self.assertRaises(SystemExit) as raised:
                INSTALLER.main()
            self.assertIn("no pip module", str(raised.exception))
            run.assert_not_called()

    def test_externally_managed_interpreter_never_invokes_pip(self):
        marker = Path(self.marker_directory) / "EXTERNALLY-MANAGED"
        marker.write_text("")
        with (
            patch.object(INSTALLER.sys, "platform", "linux"),
            patch.object(INSTALLER.sys, "version_info", (3, 12)),
            patch.object(INSTALLER.platform, "python_implementation", return_value="CPython"),
            patch.object(INSTALLER.importlib.util, "find_spec", return_value=object()),
            patch.object(INSTALLER, "STDLIB", Path(self.marker_directory)),
            patch.object(INSTALLER.sys, "prefix", "/usr"),
            patch.object(INSTALLER.sys, "base_prefix", "/usr"),
            patch.object(INSTALLER.subprocess, "run") as run,
        ):
            with self.assertRaises(SystemExit) as raised:
                INSTALLER.main()
            self.assertIn("managed by the operating system", str(raised.exception))
            run.assert_not_called()

    def test_virtual_environment_installs_despite_the_base_marker(self):
        marker = Path(self.marker_directory) / "EXTERNALLY-MANAGED"
        marker.write_text("")
        with (
            patch.object(INSTALLER.sys, "platform", "linux"),
            patch.object(INSTALLER.sys, "version_info", (3, 12)),
            patch.object(INSTALLER.platform, "python_implementation", return_value="CPython"),
            patch.object(INSTALLER.importlib.util, "find_spec", return_value=object()),
            patch.object(INSTALLER, "STDLIB", Path(self.marker_directory)),
            patch.object(INSTALLER.sys, "prefix", "/srv/project/.venv"),
            patch.object(INSTALLER.sys, "base_prefix", "/usr"),
            patch.object(INSTALLER.subprocess, "run") as run,
        ):
            INSTALLER.main()
            self.assertEqual(run.call_count, 3)
            self.assertIn("--require-hashes", run.call_args_list[0].args[0])

    def test_failed_hash_install_stops_before_runtime_install(self):
        with (
            patch.object(INSTALLER.sys, "platform", "linux"),
            patch.object(INSTALLER.sys, "version_info", (3, 12)),
            patch.object(INSTALLER.platform, "python_implementation", return_value="CPython"),
            patch.object(INSTALLER.importlib.util, "find_spec", return_value=object()),
            patch.object(INSTALLER, "STDLIB", Path(self.marker_directory)),
            patch.object(INSTALLER.sys, "prefix", "/usr"),
            patch.object(INSTALLER.sys, "base_prefix", "/usr"),
            patch.object(INSTALLER.subprocess, "run", side_effect=subprocess.CalledProcessError(1, "pip")) as run,
        ):
            with self.assertRaises(subprocess.CalledProcessError):
                INSTALLER.main()
            self.assertEqual(run.call_count, 1)
            self.assertTrue(run.call_args.kwargs["check"])
            self.assertIn("--require-hashes", run.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
