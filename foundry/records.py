"""Minimal bounded reproducibility record. Byte identity is not correctness."""
import hashlib
import json

def digest(data: bytes) -> str:
    if not isinstance(data,bytes):
        raise TypeError("bytes required")
    return hashlib.sha256(data).hexdigest()

def receipt(*, task_id, checker, input_bytes, result_bytes, outcome, limitation):
    if not all(isinstance(x,str) and x.strip() for x in (task_id,checker,limitation)):
        raise ValueError("task, checker and scope limitation required")
    if outcome not in ("PASS","FAIL","INCONCLUSIVE","NOT_RUN"):
        raise ValueError("invalid outcome")
    return {"task_id":task_id,"checker":checker,
            "input_sha256":digest(input_bytes),"result_sha256":digest(result_bytes),
            "outcome":outcome,"limitation":limitation}

def matches_bytes(record,input_bytes,result_bytes):
    return (record.get("input_sha256")==digest(input_bytes) and
            record.get("result_sha256")==digest(result_bytes))

def canonical_json(value):
    return json.dumps(value,allow_nan=False,sort_keys=True,separators=(",",":")).encode("utf-8")
