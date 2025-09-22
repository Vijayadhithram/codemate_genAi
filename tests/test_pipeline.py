import unittest
from pipeline import Pipeline, is_safe_command


class TestPipelineMappings(unittest.TestCase):
    def setUp(self):
        self.pipeline = Pipeline()

    def test_create_folder(self):
        out = self.pipeline.nl_to_command("Create a folder called test")
        self.assertEqual(out["command"], "mkdir test")
        self.assertTrue(out["safe"])

    def test_compound_create_move(self):
        out = self.pipeline.nl_to_command("create folder mydir and move file1.txt into it")
        self.assertEqual(out["command"], "mkdir mydir && mv file1.txt mydir")

    def test_move_to_folder(self):
        out = self.pipeline.nl_to_command("move report.pdf to archive")
        self.assertEqual(out["command"], "mv report.pdf archive")

    def test_copy_file(self):
        out = self.pipeline.nl_to_command("copy a.txt to b.txt")
        self.assertEqual(out["command"], "cp a.txt b.txt")

    def test_delete_file(self):
        out = self.pipeline.nl_to_command("delete file old.log")
        self.assertEqual(out["command"], "rm old.log")

    def test_delete_folder(self):
        out = self.pipeline.nl_to_command("remove folder tempdir")
        self.assertEqual(out["command"], "rm -r tempdir")

    def test_list_and_pwd(self):
        out1 = self.pipeline.nl_to_command("list files in data")
        self.assertEqual(out1["command"], "ls data")
        out2 = self.pipeline.nl_to_command("where am i")
        self.assertEqual(out2["command"], "pwd")

    def test_unrecognized(self):
        out = self.pipeline.nl_to_command("make me a sandwich")
        self.assertTrue(out["command"].startswith('echo "UNRECOGNIZED'))

    def test_root_deletion_flagged(self):
        self.assertFalse(is_safe_command("rm -rf /"))


if __name__ == "__main__":
    unittest.main()
