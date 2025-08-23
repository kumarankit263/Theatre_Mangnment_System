import csv, random, string, os
from db import get_conn  # used to fetch actual IDs for bookings

def _random_name():
    first = random.choice(["Ankit","Priya","Rohan","Neha","Amit","Sara","Vikram","Isha","Arjun","Meera"])
    last  = random.choice(["Kumar","Sharma","Singh","Gupta","Patil","Nair","Das","Reddy","Chopra","Iyer"])
    return f"{first} {last}"

def _random_email(name):
    handle = "".join(ch for ch in name.lower() if ch.isalnum())
    domain = random.choice(["example.com","mail.com","inbox.io","test.org"])
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=3))
    return f"{handle}{suffix}@{domain}"

def _random_phone():
    return random.choice(["9","8","7","6"]) + "".join(random.choices("0123456789", k=9))

def _random_genre():
    return random.choice(["Action","Comedy","Drama","Sci-Fi","Thriller","Romance","Mystery","Fantasy"])

def _random_title():
    words = ["Shadow","Echo","Quantum","Dream","Velocity","Monsoon","Phoenix","Orbit","Legacy","Mirage","Aurora","Nova"]
    return f"{random.choice(words)} {random.choice(words)}"

def generate_users_csv(path="users.csv", count=10):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["name","email","phone"])
        w.writeheader()
        for _ in range(count):
            name = _random_name()
            w.writerow({"name": name, "email": _random_email(name), "phone": _random_phone()})
    return os.path.abspath(path)

def generate_movies_csv(path="movies.csv", count=10):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["title","genre","duration"])
        w.writeheader()
        for _ in range(count):
            w.writerow({"title": _random_title(), "genre": _random_genre(), "duration": random.randint(85, 180)})
    return os.path.abspath(path)

def generate_bookings_csv_from_db(path="bookings.csv", count=10):
    """
    Reads actual user/movie IDs from DB to ensure valid foreign keys,
    then writes bookings CSV.
    """
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id FROM users"); user_ids = [r[0] for r in cur.fetchall()]
    cur.execute("SELECT id FROM movies"); movie_ids = [r[0] for r in cur.fetchall()]
    conn.close()
    if not user_ids or not movie_ids:
        # nothing to write
        with open(path, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=["user_id","movie_id","booking_date"]).writeheader()
        return os.path.abspath(path)

    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["user_id","movie_id","booking_date"])
        w.writeheader()
        for _ in range(count):
            w.writerow({
                "user_id": random.choice(user_ids),
                "movie_id": random.choice(movie_ids),
                "booking_date": f"2025-08-{random.randint(10,28):02d} {random.randint(10,22):02d}:{random.randint(0,59):02d}:00"
            })
    return os.path.abspath(path)
