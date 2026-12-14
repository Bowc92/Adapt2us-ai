# First upstream release candidates
These are reproducible direct-version candidates, not latest-version claims, security approvals or a full lock.
- tiktoken 0.12.0: https://pypi.org/project/tiktoken/0.12.0/ ; MIT upstream.
- Tokenizers 0.22.1: https://pypi.org/project/tokenizers/0.22.1/ ; Apache-2.0 upstream.
- SentencePiece 0.2.3: https://pypi.org/project/sentencepiece/0.2.3/ ; verify artifact license.
- Transformers 4.57.3: https://pypi.org/project/transformers/4.57.3/ ; optional local tokenizer pilot only; resolve compatibility separately.
- OpenAI Whisper 20250625: https://pypi.org/project/openai-whisper/ ; future speech pilot.
Exact artifact hashes, transitive dependencies, model revisions, notices and security reviews are pending. No automatic installation; no upstream binaries or weights checked in. Use a clean virtual environment and reviewed offline wheelhouse. Model loading must not trust remote code. All optional processing helpers are local prototypes, not wired to public APIs.
