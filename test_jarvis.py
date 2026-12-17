import os
import tempfile
import unittest

import commands
import storage

test = ["hi", "hello"]


class TestJarvis(unittest.TestCase):
    def setUp(self):
        # remember the current folder (os.getcwd)
        # make a temp folder (tempfile.mkdtemp) and move into it (os.chdir)
        # empty commands.tasks and commands.history with [:] = []

        self.old_folder = os.getcwd()
        folder = tempfile.mkdtemp()
        os.chdir(folder)
        commands.tasks[:] = []
        commands.history[:] = []

    def tearDown(self):
        os.chdir(self.old_folder)

    def test_add_creates_task(self):
        commands.add("buy milk")
        self.assertEqual(len(commands.tasks), 1)
        self.assertEqual(commands.tasks[0]["text"], "buy milk")
        self.assertFalse(commands.tasks[0]["done"])

    def test_add_empty(self):
        commands.add("")
        self.assertEqual(len(commands.tasks), 0)

    def test_done_marks_task(self):
        commands.add("a")
        commands.done("1")
        self.assertTrue(commands.tasks[0]["done"])

    def test_done_bad_numbers(self):
        commands.add("a")
        commands.done("5")
        commands.done("0")
        commands.done("abc")
        self.assertEqual(len(commands.tasks), 1)
        self.assertFalse(commands.tasks[0]["done"])

    def test_undo_add(self):
        commands.add("a")
        commands.undo("")
        self.assertEqual(len(commands.tasks), 0)

    def test_undo_done(self):
        commands.add("a")
        commands.done("1")
        commands.undo("")
        self.assertFalse(commands.tasks[0]["done"])

    def test_undo_nothing(self):
        commands.undo("")
        self.assertEqual(len(commands.tasks), 0)

    def test_save_and_load(self):
        storage.save_json("data/test.json", test)
        load = storage.load_json("data/test.json")
        self.assertEqual(load, test)

    def test_load_missing(self):
        loaded = storage.load_json("hello.py")
        self.assertEqual(loaded, [])
