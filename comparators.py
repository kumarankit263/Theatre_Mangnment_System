from typing import List, Dict, Any

def sort_records(records: List[dict], field: str, descending: bool = False) -> List[dict]:
    return sorted(records, key=lambda r: (r.get(field) is None, r.get(field)), reverse=descending)

def compare_records(rec1: Dict[str, Any], rec2: Dict[str, Any]) -> Dict[str, dict]:
    keys = set(rec1.keys()) | set(rec2.keys())
    return {k: {"left": rec1.get(k), "right": rec2.get(k)} for k in keys if rec1.get(k) != rec2.get(k)}
