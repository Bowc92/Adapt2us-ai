"""Optional upstream tokenizers; no automatic model or vocabulary downloads."""
from pathlib import Path

def count_tokens(text, *, backend, tokenizer_path=None, encoding=None):
    if not isinstance(text, str) or len(text) > 1_000_000:
        raise ValueError("Invalid input")
    if backend == "sentencepiece":
        import sentencepiece
        path = Path(tokenizer_path or "")
        if not path.is_file():
            raise ValueError("Local reviewed SentencePiece model required")
        return len(sentencepiece.SentencePieceProcessor(model_file=str(path)).encode(text))
    if backend == "tokenizers":
        from tokenizers import Tokenizer
        path = Path(tokenizer_path or "")
        if not path.is_file():
            raise ValueError("Local reviewed tokenizer.json required")
        return len(Tokenizer.from_file(str(path)).encode(text).ids)
    if backend == "tiktoken":
        # Use caller-provided initialized encoding. get_encoding may download assets.
        if encoding is None or not callable(getattr(encoding, "encode_ordinary", None)):
            raise ValueError("Preinitialized offline tiktoken encoding required")
        return len(encoding.encode_ordinary(text))
    raise ValueError("Unsupported tokenizer")
