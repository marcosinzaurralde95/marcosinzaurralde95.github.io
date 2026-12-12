"""Offline checks for the notebook's setup and options."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

NOTEBOOK = Path(__file__).resolve().parents[1] / 'notebooks/comfyui_colab_with_manager.ipynb'


class NotebookTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notebook = json.loads(NOTEBOOK.read_text())
        cls.namespace = {}
        exec(''.join(cls.notebook['cells'][2]['source']), cls.namespace)

    def test_notebook_format_and_clean_outputs(self):
        self.assertEqual(self.notebook['nbformat'], 4)
        for cell in self.notebook['cells']:
            if cell['cell_type'] == 'code':
                self.assertEqual(cell['outputs'], [])
                self.assertIsNone(cell['execution_count'])

    def test_restore_requires_manager(self):
        with self.assertRaisesRegex(ValueError, 'requires ComfyUI-Manager'):
            self.namespace['setup']('/unused', False, True)

    def test_setup_options(self):
        ns = self.namespace
        for manager in (False, True):
            for restore in (False, True):
                if restore and not manager:
                    continue
                with self.subTest(manager=manager, restore=restore), tempfile.TemporaryDirectory() as tmp:
                    with patch.dict(ns, {'ensure_repository': lambda *args: None, 'run': lambda *args, **kwargs: commands.append(args), 'os': FakeOS()}):
                        commands = []
                        ns['setup'](tmp, manager, restore)
                        self.assertEqual(any('restore-dependencies' in c for c in commands), restore)
                        self.assertEqual(len(commands), 1 + int(manager) + int(restore))

    def test_rejects_non_git_existing_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(RuntimeError, 'not a Git checkout'):
                self.namespace['ensure_repository'](tmp, 'unused', 'unused')

    def test_no_unquoted_shell_requirements_or_public_tunnels(self):
        source = '\n'.join(''.join(c['source']) for c in self.notebook['cells'])
        self.assertNotIn('!pip', source)
        self.assertNotIn('cloudflared tunnel', source)
        self.assertNotIn('localtunnel', source)


class FakeOS:
    def chdir(self, path):
        pass


if __name__ == '__main__':
    unittest.main()
