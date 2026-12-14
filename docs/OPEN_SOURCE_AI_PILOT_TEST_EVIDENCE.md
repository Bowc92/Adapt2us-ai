# Pilot test evidence — 2026-12-13
Executed in an isolated Python environment with source copies matching Git blob hashes, not a complete repository checkout.
- local_gateway.py 8d0e46d1dabfd8ff9877a12e3aa80885b34a28a1
- local_tokenization.py 9fd87e87a88486aec683291559ed768e0fa6ef8a
- local_processing.py 9065630354f698990d9c11c9dbc78c9b459ee790
- tests/test_open_source_gateway.py 7cc363dcb61ac03616852b037c06be3ac0426771
7/7 gateway unit tests passed: mocked provider responses, remote rejection, legacy path, tool-call rejection, tokenizer interface, no implicit download and unknown provider.
Four actual local upstream smoke checks passed: SentencePiece 0.2.1 trained on synthetic corpus; OpenCV 4.13.0 decoded synthetic image; NumPy 2.3.5 calculated summary; jsonschema 4.26.0 validated payload and rejected external reference. These environment versions are not the proposed production lock. No tiktoken, Tokenizers, Transformers, GPT-OSS, Qwen model inference or real backend tested. Full regression and release validation remain pending. Direct Git clone blocked by network resolution; no dependency installs or remote services used.
