"""Explicit local processing pilots using reviewed, separately installed upstream libraries."""
from pathlib import Path

def local_file(path, approved_root, max_bytes=16_000_000):
    root = Path(approved_root).resolve(strict=True)
    p = Path(path).resolve(strict=True)
    if not p.is_file() or not p.is_relative_to(root) or p.stat().st_size > max_bytes:
        raise ValueError("Unapproved or oversized local asset")
    return p

def image_metadata(path, *, approved_root):
    # Only approved local images; no network or camera discovery.
    import cv2
    import numpy as np
    p = local_file(path, approved_root)
    data = np.frombuffer(p.read_bytes(), dtype=np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_REDUCED_COLOR_4)
    if image is None:
        raise ValueError("Invalid or unsupported image")
    h, w = image.shape[:2]
    if h*w > 16_000_000:
        raise ValueError("Decoded image exceeds pilot limit")
    return {"preview_width":int(w),"preview_height":int(h),"channels":int(image.shape[2])}

def validate_tool_payload(payload, schema):
    # Validation only, never dispatch a tool. Restrict to trusted local schema.
    from jsonschema import Draft202012Validator
    Draft202012Validator.check_schema(schema)
    # Reject remote schema references; this pilot does not resolve refs.
    def check(node):
        if isinstance(node,dict):
            if "$ref" in node or "$dynamicRef" in node:
                raise ValueError("Schema references not supported")
            for value in node.values(): check(value)
        elif isinstance(node,list):
            for value in node: check(value)
    check(schema)
    Draft202012Validator(schema).validate(payload)
    return {"valid":True,"execution":"none"}

def summarize_numbers(values):
    import numpy as np
    if not isinstance(values,list) or not 1 <= len(values) <= 100000:
        raise ValueError("Invalid sample")
    if any(type(v) not in (int,float) for v in values):
        raise ValueError("Numeric values required")
    a = np.asarray(values,dtype=np.float64)
    if not np.isfinite(a).all():
        raise ValueError("Nonfinite sample")
    mean=float(a.mean())
    if not np.isfinite(mean):
        raise ValueError("Mean overflow")
    return {"count":len(values),"mean":mean,"min":float(a.min()),"max":float(a.max())}

def local_transformers_tokenizer(model_dir, *, approved_root):
    from transformers import AutoTokenizer
    root=Path(approved_root).resolve(strict=True)
    p=Path(model_dir).resolve(strict=True)
    if not p.is_dir() or not p.is_relative_to(root):
        raise ValueError("Reviewed local model directory required")
    return AutoTokenizer.from_pretrained(str(p),local_files_only=True,trust_remote_code=False)
