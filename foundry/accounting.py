"""Simple offline research accounting, not a runtime authorizer."""
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

CATEGORIES = {"input_tokens", "output_tokens", "tool_calls", "wall_ms", "human_ms", "api_usd"}

@dataclass(frozen=True)
class Usage:
    event_id: str
    category: str
    amount: str | int | None
    source: str  # measured, estimated, unknown

def _amount(v):
    if type(v) not in (str,int,Decimal):
        raise ValueError("use exact decimal amounts")
    try:
        x=Decimal(v)
    except InvalidOperation as exc:
        raise ValueError("invalid amount") from exc
    if not x.is_finite() or x<0:
        raise ValueError("usage must be finite and nonnegative")
    return x

def summarize(events):
    seen=set()
    measured=defaultdict(Decimal)
    estimated=defaultdict(Decimal)
    unknown=defaultdict(int)
    for e in events:
        if not isinstance(e,Usage) or not isinstance(e.event_id,str) or not e.event_id or e.event_id in seen:
            raise ValueError("missing or duplicate event ID")
        seen.add(e.event_id)
        if e.category not in CATEGORIES:
            raise ValueError("unknown usage category")
        if e.source=="unknown":
            if e.amount is not None:
                raise ValueError("unknown usage must not claim numeric amount")
            unknown[e.category]+=1
        else:
            x=_amount(e.amount)
            if e.category!="api_usd" and x!=x.to_integral_value():
                raise ValueError("noncurrency usage must be integral")
            if e.source=="measured":
                measured[e.category]+=x
            elif e.source=="estimated":
                estimated[e.category]+=x
            else:
                raise ValueError("unknown measurement source")
    return {"measured":dict(measured),"estimated":dict(estimated),"unknown_events":dict(unknown)}

def compare_budget(summary, category, limit):
    if category not in CATEGORIES:
        raise ValueError("unknown category")
    cap=_amount(limit)
    # Known measured consumption is a lower bound; estimates are separate.
    used=summary["measured"].get(category,Decimal(0))
    est=summary["estimated"].get(category,Decimal(0))
    unknown=summary["unknown_events"].get(category,0)
    if used>cap:
        return "EXCEEDED"
    if unknown or category in summary["estimated"] or category not in summary["measured"]:
        return "UNCERTAIN"
    return "WITHIN_RECORDED_LIMIT"
