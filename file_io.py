import csv, json
from typing import Iterable, Sequence
from db import get_conn
from validators import is_valid_email, is_valid_phone

# -------- IMPORTS --------
def import_users_from_csv(csv_path, delimiter=',', encoding='utf-8'):
    conn = get_conn(); cur = conn.cursor()
    imported, errors = 0, []
    with open(csv_path, encoding=encoding, newline='') as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        for i, row in enumerate(reader, start=2):
            name, email, phone = (row.get("name","").strip(),
                                  row.get("email","").strip(),
                                  row.get("phone","").strip())
            if not name or not is_valid_email(email) or not is_valid_phone(phone):
                errors.append(f"Line {i}: invalid data {row}"); continue
            try:
                cur.execute("INSERT INTO users(name,email,phone) VALUES (?,?,?)", (name,email,phone))
                imported += 1
            except Exception as e:
                errors.append(f"Line {i}: {e}")
    conn.commit(); conn.close()
    return imported, errors

def import_movies_from_csv(csv_path, delimiter=',', encoding='utf-8'):
    conn = get_conn(); cur = conn.cursor()
    imported, errors = 0, []
    with open(csv_path, encoding=encoding, newline='') as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        for i, row in enumerate(reader, start=2):
            title, genre = row.get("title","").strip(), row.get("genre","").strip()
            try: duration = int((row.get("duration","0") or "0").strip())
            except: duration = 0
            if not title or not genre or duration <= 0:
                errors.append(f"Line {i}: invalid data {row}"); continue
            try:
                cur.execute("INSERT INTO movies(title,genre,duration) VALUES (?,?,?)", (title,genre,duration))
                imported += 1
            except Exception as e:
                errors.append(f"Line {i}: {e}")
    conn.commit(); conn.close()
    return imported, errors

def import_bookings_from_csv(csv_path, delimiter=',', encoding='utf-8'):
    conn = get_conn(); cur = conn.cursor()
    imported, errors = 0, []
    with open(csv_path, encoding=encoding, newline='') as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        for i, row in enumerate(reader, start=2):
            try:
                uid = int((row.get("user_id","0") or "0").strip())
                mid = int((row.get("movie_id","0") or "0").strip())
            except: errors.append(f"Line {i}: invalid IDs {row}"); continue
            date = (row.get("booking_date","") or "").strip()
            if not date:
                errors.append(f"Line {i}: missing booking_date {row}"); continue
            try:
                cur.execute("INSERT INTO bookings(user_id,movie_id,booking_date) VALUES (?,?,?)", (uid,mid,date))
                imported += 1
            except Exception as e:
                errors.append(f"Line {i}: {e}")
    conn.commit(); conn.close()
    return imported, errors

# -------- EXPORTS (user-selectable) --------
def _filter_fields(records: Iterable[dict], fieldnames: Sequence[str]):
    for r in records:
        yield {k: r.get(k) for k in fieldnames}

def export_to_csv(records: Iterable[dict], path: str, fieldnames: Sequence[str], encoding="utf-8"):
    with open(path, "w", newline="", encoding=encoding) as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in _filter_fields(records, fieldnames):
            w.writerow(r)

def export_to_json(records: Iterable[dict], path: str, fieldnames: Sequence[str] = None, encoding="utf-8"):
    data = list(records if fieldnames is None else _filter_fields(records, fieldnames))
    with open(path, "w", encoding=encoding) as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
