import re
from typing import Any, Dict, Iterable, List, Union

EMAIL_RE = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")
PHONE_RE = re.compile(r"^\d{10}$")

def is_valid_email(email: str) -> bool:
    """Validate an email address format."""
    if not email:
        return False
    return EMAIL_RE.match(email) is not None

def is_valid_phone(phone: str) -> bool:
    """Validate a 10-digit phone number."""
    if not phone:
        return False
    return PHONE_RE.match(phone) is not None

def regex_search(
    records: Iterable[Union[Dict[str, Any], Any]], 
    pattern: str, 
    fields: List[str], 
    ignore_case: bool = True
) -> List[Dict[str, Any]]:
    """
    Search through a collection of records for a regex pattern in specified fields.
    """
    flags = re.IGNORECASE if ignore_case else 0
    rx = re.compile(pattern, flags)
    out = []
    
    for rec in records:
        for f in fields:
            # Safely extract value based on record type
            if isinstance(rec, dict):
                val = rec.get(f)
            else:
                try:
                    val = rec[f]
                except (KeyError, IndexError, TypeError):
                    val = None
            
            # Skip if the field is missing or None to prevent "None" string matching
            if val is None:
                continue
                
            if rx.search(str(val)):
                out.append(rec if isinstance(rec, dict) else dict(rec))
                break  # Match found for this record, move to the next record
                
    return out
