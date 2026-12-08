"""Tests for partitioning workflow files between zizmor audits."""

import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SELECTOR = ROOT / ".github/scripts/select-zizmor-workflows.sh"


class ZizmorWorkflowSelectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.workflows = self.root / ".github/workflows"
        self.workflows.mkdir(parents=True)

    def add_workflows(self, *names):
        for name in names:
            (self.workflows / name).touch()

    def select(self):
        return subprocess.run(
            ["bash", str(SELECTOR)],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_every_workflow_is_assigned_to_the_expected_audit(self):
        self.add_workflows(
            "knowledge-base.yml",
            "knowledge-base-issue-artifact.yml",
            "existing.lock.yml",
            "new-workflow.yaml",
            ".hidden.yml",
            "not-a-workflow.txt",
        )
        nested = self.workflows / "nested"
        nested.mkdir()
        (nested / "action.yml").touch()
        result = self.select()
        self.assertEqual(result.returncode, 0, result.stderr)
        outputs = dict(line.split("=", 1) for line in result.stdout.splitlines())
        self.assertEqual(
            set(outputs["online"].split()),
            {
                ".github/workflows/existing.lock.yml",
                ".github/workflows/new-workflow.yaml",
                ".github/workflows/.hidden.yml",
                ".github/workflows/nested",
            },
        )
        self.assertEqual(
            set(outputs["private"].split()),
            {
                ".github/workflows/knowledge-base.yml",
                ".github/workflows/knowledge-base-issue-artifact.yml",
            },
        )

    def test_missing_private_caller_fails(self):
        self.add_workflows("knowledge-base.yml", "other.yml")
        result = self.select()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Both Knowledge Base workflow callers must exist", result.stderr)

    def test_no_online_workflows_fails(self):
        self.add_workflows("knowledge-base.yml", "knowledge-base-issue-artifact.yml")
        result = self.select()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("No workflows found for online", result.stderr)

    def test_path_that_cannot_be_passed_to_the_action_fails(self):
        self.add_workflows(
            "knowledge-base.yml",
            "knowledge-base-issue-artifact.yml",
            "other.yml",
        )
        for name in ("unsupported workflow.yml", "unsafe[1].yaml"):
            with self.subTest(name=name):
                path = self.workflows / name
                path.touch()
                try:
                    result = self.select()
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("Unsupported workflow path", result.stderr)
                finally:
                    path.unlink()

    def test_symlinked_directory_fails(self):
        self.add_workflows(
            "knowledge-base.yml",
            "knowledge-base-issue-artifact.yml",
            "other.yml",
        )
        (self.workflows / "linked").symlink_to(self.root, target_is_directory=True)
        result = self.select()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Symlinked workflow input is not supported", result.stderr)


if __name__ == "__main__":
    unittest.main()
