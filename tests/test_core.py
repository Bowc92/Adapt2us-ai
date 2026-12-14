import unittest
from adapt2us_ai.core import chat

class ChatTests(unittest.TestCase):
    def test_local_mock(self):
        r=chat([{"role":"user","content":"Hello"}],"local",transport=lambda p:{"choices":[{"message":{"content":"Hi"}}]})
        self.assertEqual(r["content"],"Hi")
        self.assertEqual(r["execution"],"none")
    def test_remote_blocked(self):
        with self.assertRaises(ValueError):
            chat([{"role":"user","content":"Hi"}],"remote",provider="openai",transport=lambda p:self.fail("network"))
    def test_invalid_role(self):
        with self.assertRaises(ValueError):
            chat([{"role":"system","content":"x"}],"local",transport=lambda p:self.fail("network"))
    def test_tool_output_rejected(self):
        with self.assertRaises(ValueError):
            chat([{"role":"user","content":"Hi"}],"local",transport=lambda p:{"choices":[{"message":{"content":"x","tool_calls":[{}]}}]})
