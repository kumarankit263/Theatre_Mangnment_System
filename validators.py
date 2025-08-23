import re

EMAIL_RE = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
PHONE_RE = re.compile(r"^\d{10}$")

def is_valid_email(email: str) -> bool:
    return EMAIL_RE.match(email or "") is not None

def is_valid_phone(phone: str) -> bool:
    return PHONE_RE.match(phone or "") is not None

def regex_search(records, pattern: str, fields, ignore_case=True):
    flags = re.IGNORECASE if ignore_case else 0
    rx = re.compile(pattern, flags)
    out = []
    for rec in records:
        for f in fields:
            val = str(rec.get(f) if isinstance(rec, dict) else rec[f])
            if rx.search(val):
                out.append(rec if isinstance(rec, dict) else dict(rec))
                break
    return out
