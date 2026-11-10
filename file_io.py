import csv
import json
from typing import Iterable, Sequence
from db import get_conn
from validators import is_valid_email, is_valid_phone

# ==========================================
# IMPORTS FROM CSV
# ==========================================

def import_users_from_csv(csv_path, delimiter=',', encoding='utf-8'):
    """
    Imports users from a CSV file into the database.
    Validates name, email, and phone before insertion.
    Returns a tuple of (imported_count, list_of_errors).
    """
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
    """
    Imports movies from a CSV file.
    Validates title, genre, and duration (> 0).
    """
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
    """
    Imports user movie bookings from a CSV file.
    Validates user_id, movie_id, and booking_date presence.
    """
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


# ==========================================
# IMPORTS FROM JSON (NEW)
# ==========================================

def import_users_from_json(json_path, encoding='utf-8'):
    """
    Imports users from a JSON list of dictionaries.
    Performs validation identical to the CSV importer.
    """
    conn = get_conn(); cur = conn.cursor()
    imported, errors = 0, []
    
    with open(json_path, encoding=encoding) as f:
        try:
            records = json.load(f)
        except json.JSONDecodeError as e:
            return 0, [f"Invalid JSON format: {e}"]

    for i, row in enumerate(records, start=1):
        name = str(row.get("name", "")).strip()
        email = str(row.get("email", "")).strip()
        phone = str(row.get("phone", "")).strip()

        if not name or not is_valid_email(email) or not is_valid_phone(phone):
            errors.append(f"Record {i}: invalid data {row}")
            continue
        try:
            cur.execute("INSERT INTO users(name, email, phone) VALUES (?, ?, ?)", (name, email, phone))
            imported += 1
        except Exception as e:
            errors.append(f"Record {i}: {e}")

    conn.commit()
    conn.close()
    return imported, errors


# ==========================================
# EXPORTS (User-Selectable & Database Table Helpers)
# ==========================================

def _filter_fields(records: Iterable[dict], fieldnames: Sequence[str]):
    """Generator to yield only the requested subset of fields from records."""
    for r in records:
        yield {k: r.get(k) for k in fieldnames}

def export_to_csv(records: Iterable[dict], path: str, fieldnames: Sequence[str], encoding="utf-8"):
    """Exports an iterable of dictionary records to a CSV file."""
    with open
