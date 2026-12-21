import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.zone("01234",{"01":"a","012":"b"}) == "b")
        self.assertTrue(app.zone("9",{"9":"a"}) == "a")
        self.assertTrue(app.zone("9",{}) is None)
        self.assertTrue(app.zone("9",{"9":"a"}) == "a")
