# from datetime import datetime
# from db import get_conn
# from validators import is_valid_email, is_valid_phone

# # ---------- Users ----------
# def add_user(name, email, phone):
#     if not is_valid_email(email): raise ValueError("Invalid email")
#     if not is_valid_phone(phone): raise ValueError("Invalid phone (10 digits)")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO users(name,email,phone) VALUES (?,?,?)", (name,email,phone))
#     conn.commit(); conn.close()

# def get_users():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("SELECT * FROM users")
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close(); return rows

# def update_user(user_id, name, email, phone):
#     if not is_valid_email(email): raise ValueError("Invalid email")
#     if not is_valid_phone(phone): raise ValueError("Invalid phone")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("UPDATE users SET name=?, email=?, phone=? WHERE id=?", (name,email,phone,user_id))
#     conn.commit(); conn.close()

# def delete_user(user_id):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("DELETE FROM users WHERE id=?", (user_id,))
#     conn.commit(); conn.close()

# # ---------- Movies ----------
# def add_movie(title, genre, duration):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO movies(title,genre,duration) VALUES (?,?,?)", (title,genre,int(duration)))
#     conn.commit(); conn.close()

# def get_movies():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("SELECT * FROM movies")
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close(); return rows

# def update_movie(movie_id, title, genre, duration):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("UPDATE movies SET title=?, genre=?, duration=? WHERE id=?", (title,genre,int(duration),movie_id))
#     conn.commit(); conn.close()

# def delete_movie(movie_id):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("DELETE FROM movies WHERE id=?", (movie_id,))
#     conn.commit(); conn.close()

# # ---------- Bookings ----------
# def book_movie(user_id, movie_id, when=None):
#     when = when or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO bookings(user_id, movie_id, booking_date) VALUES (?,?,?)",
#                 (int(user_id), int(movie_id), when))
#     conn.commit(); conn.close()

# def get_booking_details():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("""
#         SELECT b.id AS booking_id, u.id AS user_id, u.name AS user_name, u.email AS user_email,
#                m.id AS movie_id, m.title AS movie_title, m.genre AS movie_genre, m.duration AS duration,
#                b.booking_date
#         FROM bookings b
#         JOIN users u ON u.id = b.user_id
#         JOIN movies m ON m.id = b.movie_id
#         ORDER BY b.booking_date DESC, b.id DESC
#     """)
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close(); return rows



# from datetime import datetime
# from db import get_conn
# from validators import is_valid_email, is_valid_phone

# # ---------- Users ----------
# def add_user(name, email, phone):
#     if not is_valid_email(email): 
#         raise ValueError("Invalid email")
#     if not is_valid_phone(phone): 
#         raise ValueError("Invalid phone (10 digits)")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO users(name,email,phone) VALUES (?,?,?)", (name,email,phone))
#     conn.commit(); conn.close()

# def get_users():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("SELECT * FROM users")
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close(); return rows

# def update_user(user_id, name, email, phone):
#     if not is_valid_email(email): 
#         raise ValueError("Invalid email")
#     if not is_valid_phone(phone): 
#         raise ValueError("Invalid phone")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("UPDATE users SET name=?, email=?, phone=? WHERE id=?", (name,email,phone,user_id))
#     conn.commit(); conn.close()

# # ❌ delete_user REMOVED

# # ---------- Movies ----------
# def add_movie(title, genre, duration):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO movies(title,genre,duration) VALUES (?,?,?)", (title,genre,int(duration)))
#     conn.commit(); conn.close()

# def get_movies():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("SELECT * FROM movies")
#     rows = [dict(r) for r in cur.fetchall()]
#     conn.close(); return rows

# # ❌ update_movie REMOVED

# def delete_movie(movie_id):
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("DELETE FROM movies WHERE id=?", (movie_id,))
#     conn.commit(); conn.close()

# # ---------- Bookings ----------
# def book_movie(user_id, movie_id, when=None):
#     when = when or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("INSERT INTO bookings(user_id, movie_id, booking_date) VALUES (?,?,?)",
#                 (int(user_id), int(movie_id), when))
#     conn.commit(); conn.close()

# def get_booking_details():
#     conn = get_conn(); cur = conn.cursor()
#     cur.execute("""
#         SELECT b.id AS booking_id, u.id AS user_id, u.name AS user_name, u.email AS user_email,
#                m.id AS movie_id, m.title AS movie_title, m.genre AS movie_genre, m.duration AS duration,
#                b.booking_date
#         FROM bookings b
#         JOIN users u ON u.id = b.user_id
#         JOIN movies m ON m.id = b.movie_id



```python
from datetime import datetime
from db import get_conn
from validators import is_valid_email, is_valid_phone

# ---------- Users ----------
def add_user(name, email, phone):
    if not is_valid_email(email):
        raise ValueError("Invalid email")
    if not is_valid_phone(phone):
        raise ValueError("Invalid phone (10 digits)")
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO users(name,email,phone) VALUES (?,?,?)", (name,email,phone))
    conn.commit(); conn.close()

def get_users():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def get_user_by_id(user_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE id=?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def update_user(user_id, name, email, phone):
    if not is_valid_email(email):
        raise ValueError("Invalid email")
    if not is_valid_phone(phone):
        raise ValueError("Invalid phone")
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE users SET name=?, email=?, phone=? WHERE id=?", (name,email,phone,user_id))
    conn.commit(); conn.close()

# ---------- Movies ----------
def add_movie(title, genre, duration):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO movies(title,genre,duration) VALUES (?,?,?)", (title,genre,int(duration)))
    conn.commit(); conn.close()

def get_movies():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM movies")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def get_movie_by_id(movie_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM movies WHERE id=?", (movie_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def search_movies(title):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM movies WHERE title LIKE ?", ('%' + title + '%',))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def update_movie(movie_id, title, genre, duration):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE movies SET title=?, genre=?, duration=? WHERE id=?", (title,genre,int(duration),movie_id))
    conn.commit(); conn.close()

def delete_movie(movie_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM movies WHERE id=?", (movie_id,))
    conn.commit(); conn.close()

# ---------- Bookings ----------
def book_movie(user_id, movie_id, when=None):
    when = when or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO bookings(user_id, movie_id, booking_date) VALUES (?,?,?)",
                (int(user_id), int(movie_id), when))
    conn.commit(); conn.close()

def get_bookings():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM bookings ORDER BY booking_date DESC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def get_booking_details():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""
        SELECT b.id AS booking_id, u.id AS user_id, u.name AS user_name, u.email AS user_email,
               m.id AS movie_id, m.title AS movie_title, m.genre AS movie_genre, m.duration AS duration,
               b.booking_date
        FROM bookings b
        JOIN users u ON u.id = b.user_id
        JOIN movies m ON m.id = b.movie_id
        ORDER BY b.booking_date DESC, b.id DESC
    """)
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def get_booking_by_id(booking_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT * FROM bookings WHERE id=?", (booking_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None

def cancel_booking(booking_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM bookings WHERE id=?", (booking_id,))
    conn.commit(); conn.close()

def get_user_bookings(user_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""
        SELECT b.id AS booking_id, m.title, m.genre, m.duration, b.booking_date
        FROM bookings b
        JOIN movies m ON m.id = b.movie_id
        WHERE b.user_id=?
        ORDER BY b.booking_date DESC
    """, (user_id,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows

def get_movie_booking_count(movie_id):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total FROM bookings WHERE movie_id=?", (movie_id,))
    row = cur.fetchone()
    conn.close()
    return row["total"]

def get_total_bookings():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total FROM bookings")
    row = cur.fetchone()
    conn.close()
    return row["total"]
```
        ORDER BY b.booking_date DESC, b.id DESC
    """)
    rows = [dict(r) for r in cur.fetchall()]
    conn.close(); return rows
