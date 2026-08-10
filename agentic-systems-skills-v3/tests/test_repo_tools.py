from __future__ import annotations
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); assert spec.loader; spec.loader.exec_module(mod); return mod

class InstallerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inst=load_module('install_skill',ROOT/'scripts/install_skill.py')

    def test_rejects_path_traversal_name(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError): self.inst.install('../escape',td)

    def test_installs_expected_skill(self):
        with tempfile.TemporaryDirectory() as td:
            dst=self.inst.install('agent-workflow-router',td)
            self.assertTrue((dst/'SKILL.md').is_file())
            self.assertEqual(dst.parent,Path(td).resolve())

    def test_force_replaces_symlink_without_following_it(self):
        with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as outside:
            target=Path(td); outside_path=Path(outside)
            sentinel=outside_path/'sentinel.txt'; sentinel.write_text('safe',encoding='utf-8')
            link=target/'agent-workflow-router'; link.symlink_to(outside_path,target_is_directory=True)
            dst=self.inst.install('agent-workflow-router',td,force=True)
            self.assertTrue((dst/'SKILL.md').is_file())
            self.assertEqual(sentinel.read_text(encoding='utf-8'),'safe')

class ValidatorSmokeTests(unittest.TestCase):
    def run_script(self,name):
        cp=subprocess.run([sys.executable,str(ROOT/'scripts'/name)],cwd=ROOT,text=True,capture_output=True)
        self.assertEqual(cp.returncode,0,msg=cp.stdout+'\n'+cp.stderr)

    def test_skill_validation(self): self.run_script('validate_skills.py')
    def test_registry_validation(self): self.run_script('validate_registry.py')
    def test_composition_validation(self): self.run_script('validate_composition.py')
    def test_eval_validation(self): self.run_script('validate_evals.py')
    def test_security_scan(self): self.run_script('security_scan.py')

if __name__=='__main__': unittest.main()
