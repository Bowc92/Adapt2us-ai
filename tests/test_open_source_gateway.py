import unittest
from adapt2us_ai.local_gateway import chat, endpoint
from adapt2us_ai.local_tokenization import count_tokens

class GatewayTests(unittest.TestCase):
    def test_local_providers(self):
        for provider in ("lemonade", "llama.cpp", "vllm", "ollama"):
            result = chat(provider, "synthetic", [{"role":"user","content":"hello"}],
                          transport=lambda url, payload: {"choices":[{"message":{"content":"ok"}}]})
            self.assertEqual(result["execution"], "none")
    def test_reject_remote(self):
        for url in ("http://example.com:8000/v1", "http://127.0.0.1:8000/v1?x=1",
                    "http://127.0.0.1:8000@evil.com:8000/v1", "https://127.0.0.1:8000/v1"):
            with self.assertRaises(ValueError):
                endpoint("vllm", url)
    def test_tools_rejected(self):
        with self.assertRaises(ValueError):
            chat("lemonade", "synthetic", [{"role":"user","content":"hello"}],
                 transport=lambda u,p: {"choices":[{"message":{"content":"x","tool_calls":[{}]}}]})
    def test_legacy_path(self):
        self.assertEqual(endpoint("lemonade", "http://127.0.0.1:8000/api/v1"),
                         "http://127.0.0.1:8000/api/v1/chat/completions")
    def test_no_implicit_tokenizer_download(self):
        with self.assertRaises(ValueError):
            count_tokens("hello", backend="tiktoken")
    def test_encoding(self):
        class Fake:
            def encode_ordinary(self, text): return text.split()
        self.assertEqual(count_tokens("two words", backend="tiktoken", encoding=Fake()), 2)
    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            endpoint("cloud")
if __name__ == "__main__":
    unittest.main()
