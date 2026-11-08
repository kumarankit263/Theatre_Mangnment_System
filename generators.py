from datetime import datetime, timedelta

# =====================================================================
# 1. Reviews / Feedback CSV Generator
# =====================================================================
def generate_reviews_csv_from_db(path="reviews.csv", count=15):
    """
    Generates user reviews for movies using valid IDs from the DB.
    Includes numerical ratings (1-5) and random sample feedback comments.
    """
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id FROM users")
    user_ids = [r[0] for r in cur.fetchall()]
    cur.execute("SELECT id FROM movies")
    movie_ids = [r[0] for r in cur.fetchall()]
    conn.close()

    sample_comments = [
        "Masterpiece, loved the cinematography!",
        "Pacing was slow in the second half.",
        "Great performance by the lead cast.",
        "Predictable plot, but decent background score.",
        "Must watch in theatres!",
        "Average storyline, expected much better.",
        "Incredible direction and sound design."
    ]

    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["user_id", "movie_id", "rating", "review_text", "created_at"])
        w.writeheader()
        
        if not user_ids or not movie_ids:
            return os.path.abspath(path)

        for _ in range(count):
            w.writerow({
                "user_id": random.choice(user_ids),
                "movie_id": random.choice(movie_ids),
                "rating": random.randint(1, 5),
                "review_text": random.choice(sample_comments),
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    return os.path.abspath(path)


# =====================================================================
# 2. Database Importer / Ingestion Utility
# =====================================================================
def load_csv_to_db(csv_path, table_name):
    """
    Reads rows from a generated CSV file and inserts them into the
    specified database table using parameterized SQL queries.
    """
    if not os.path.exists(csv_path):
        print(f"File not found: {csv_path}")
        return 0

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print(f"No data in {csv_path} to insert.")
        return 0

    columns = list(rows[0].keys())
    placeholders = ", ".join(["%s"] * len(columns))  # Use '?' if using sqlite3
    col_names = ", ".join(columns)
    sql = f"INSERT INTO {table_name} ({col_names}) VALUES ({placeholders})"

    conn = get_conn()
    cur = conn.cursor()
    inserted_count = 0

    for row in rows:
        values = [row[col] for col in columns]
        cur.execute(sql, values)
        inserted_count += 1

    conn.commit()
    conn.close()
    print(f"Successfully inserted {inserted_count} rows into '{table_name}'.")
    return inserted_count


# =====================================================================
# 3. Pipeline Orchestrator (Run all steps sequentially)
# =====================================================================
def run_seed_pipeline(user_count=20, movie_count=10, booking_count=30):
    """
    Runs the entire ingestion lifecycle:
    1. Generates and imports base entities (Users & Movies).
    2. Generates relational entities (Bookings & Reviews) referencing real IDs.
    3. Imports relational data into the DB.
    """
    print("--- Step 1: Generating Base CSVs ---")
    users_csv = generate_users_csv("users.csv", count=user_count)
    movies_csv = generate_movies_csv("movies.csv", count=movie_count)

    print("--- Step 2: Ingesting Users & Movies into DB ---")
    load_csv_to_db(users_csv, "users")
    load_csv_to_db(movies_csv, "movies")

    print("--- Step 3: Generating Relational CSVs from DB IDs ---")
    bookings_csv = generate_bookings_csv_from_db("bookings.csv", count=booking_count)
    reviews_csv = generate_reviews_csv_from_db("reviews.csv", count=15)

    print("--- Step 4: Ingesting Bookings & Reviews ---")
    load_csv_to_db(bookings_csv, "bookings")
    load_csv_to_db(reviews_csv, "reviews")

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    # Execute full pipeline
    run_seed_pipeline(user_count=15, movie_count=8, booking_count=25)
