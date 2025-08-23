# from db import create_tables
# from crud import (add_user, get_users, update_user, delete_user,
#                   add_movie, get_movies, update_movie, delete_movie,
#                   book_movie, get_booking_details)
# from search import search_users, search_movies, search_bookings
# from file_io import (import_users_from_csv, import_movies_from_csv, import_bookings_from_csv,
#                      export_to_csv, export_to_json)
# from comparators import sort_records, compare_records
# from generators import generate_users_csv, generate_movies_csv, generate_bookings_csv_from_db

# DEFAULT_FIELDS = {
#     "users":    ["id","name","email","phone"],
#     "movies":   ["id","title","genre","duration"],
#     "bookings": ["booking_id","user_id","user_name","user_email","movie_id","movie_title","movie_genre","duration","booking_date"],
# }

# def print_menu():
#     print("\n🎭 THEATRE MANAGEMENT SYSTEM 🎬")
#     print("1. Generate CSVs (users/movies), Import, then Generate+Import Bookings, Show all")
#     print("2. View Users")
#     print("3. View Movies")
#     print("4. View Bookings")
#     print("5. Add User")
#     print("6. Add Movie")
#     print("7. Book a Movie")
#     print("8. Search Users (Regex)")
#     print("9. Search Movies (Regex)")
#     print("10. Search Bookings (Regex)")
#     print("11. Export Selected (CSV/JSON) – choose entity, fields, and filter")
#     print("12. Sort Movies by Duration (desc)")
#     print("13. Compare Two Movies by ID")
#     print("0. Exit")

# def select_fields(entity: str):
#     defaults = DEFAULT_FIELDS[entity]
#     print(f"Available fields for {entity}: {', '.join(defaults)}")
#     raw = input("Enter fields to export (comma-separated) or press Enter for defaults: ").strip()
#     if not raw:
#         return defaults
#     requested = [f.strip() for f in raw.split(",") if f.strip()]
#     # keep only known fields, preserve order
#     return [f for f in requested if f in defaults] or defaults

# def pick_records(entity: str):
#     """
#     Returns list[dict] filtered by user's choice:
#       - all
#       - by IDs (comma-separated)
#       - by regex
#     """
#     if entity == "users":
#         allrecs = get_users()
#         key = "id"
#         search_fn = search_users
#     elif entity == "movies":
#         allrecs = get_movies()
#         key = "id"
#         search_fn = search_movies
#     else:
#         allrecs = get_booking_details()
#         key = "booking_id"
#         search_fn = search_bookings

#     print("Filter options: 1) All  2) By IDs  3) By Regex")
#     opt = input("Choose filter [1/2/3]: ").strip() or "1"

#     if opt == "1":
#         return allrecs
#     elif opt == "2":
#         ids = input("Enter IDs (comma-separated): ")
#         wanted = {int(i.strip()) for i in ids.split(",") if i.strip().isdigit()}
#         return [r for r in allrecs if r.get(key) in wanted]
#     elif opt == "3":
#         pat = input("Enter regex pattern: ").strip()
#         return search_fn(pat)
#     else:
#         print("Invalid option, exporting all.")
#         return allrecs

# def action_generate_import_show():
#     # Generate users/movies CSV
#     u_csv = generate_users_csv("users.csv", count=int(input("How many users to generate? [default 10] ") or "10"))
#     m_csv = generate_movies_csv("movies.csv", count=int(input("How many movies to generate? [default 10] ") or "10"))

#     # Import users/movies
#     ui, ue = import_users_from_csv(u_csv); print(f"Users imported: {ui}, errors: {len(ue)}")
#     mi, me = import_movies_from_csv(m_csv); print(f"Movies imported: {mi}, errors: {len(me)}")

#     # Generate bookings using actual DB IDs and import
#     b_csv = generate_bookings_csv_from_db("bookings.csv", count=int(input("How many bookings to generate? [default 10] ") or "10"))
#     bi, be = import_bookings_from_csv(b_csv); print(f"Bookings imported: {bi}, errors: {len(be)}")

#     # Show all
#     print("\n✅ USERS:")
#     for r in get_users(): print(r)
#     print("\n✅ MOVIES:")
#     for r in get_movies(): print(r)
#     print("\n✅ BOOKINGS:")
#     for r in get_booking_details(): print(r)

# def action_export_selected():
#     ent = input("Export entity [users/movies/bookings]: ").strip().lower()
#     if ent not in ("users","movies","bookings"):
#         print("Invalid entity."); return

#     fields = select_fields(ent)
#     recs = pick_records(ent)

#     base = input("Output base filename (no extension) [default export]: ").strip() or "export"
#     want_csv  = input("Write CSV? [y/N]: ").strip().lower() == "y"
#     want_json = input("Write JSON? [y/N]: ").strip().lower() == "y"
#     if not want_csv and not want_json:
#         print("Nothing selected to export."); return

#     if want_csv:
#         path = f"{base}_{ent}.csv"
#         export_to_csv(recs, path, fields)
#         print(f"✅ CSV written: {path}")

#     if want_json:
#         path = f"{base}_{ent}.json"
#         export_to_json(recs, path, fields)
#         print(f"✅ JSON written: {path}")

# def run():
#     create_tables()
#     while True:
#         print_menu()
#         choice = input("Enter choice: ").strip()

#         try:
#             if choice == "1":
#                 action_generate_import_show()

#             elif choice == "2":
#                 for r in get_users(): print(r)

#             elif choice == "3":
#                 for r in get_movies(): print(r)

#             elif choice == "4":
#                 for r in get_booking_details(): print(r)

#             elif choice == "5":
#                 add_user(input("Name: "), input("Email: "), input("Phone(10d): "))
#                 print("✅ User added.")

#             elif choice == "6":
#                 add_movie(input("Title: "), input("Genre: "), int(input("Duration(min): ")))
#                 print("✅ Movie added.")

#             elif choice == "7":
#                 book_movie(int(input("User ID: ")), int(input("Movie ID: ")))
#                 print("✅ Booking added.")

#             elif choice == "8":
#                 for r in search_users(input("Regex: ")): print(r)

#             elif choice == "9":
#                 for r in search_movies(input("Regex: ")): print(r)

#             elif choice == "10":
#                 for r in search_bookings(input("Regex: ")): print(r)

#             elif choice == "11":
#                 action_export_selected()

#             elif choice == "12":
#                 for m in sort_records(get_movies(), "duration", descending=True):
#                     print(m)

#             elif choice == "13":
#                 m1 = int(input("Movie ID 1: ")); m2 = int(input("Movie ID 2: "))
#                 m = {x["id"]: x for x in get_movies()}
#                 print(compare_records(m.get(m1, {}), m.get(m2, {})))

#             elif choice == "0":
#                 print("Goodbye 👋"); break
#             else:
#                 print("❌ Invalid choice.")

#         except Exception as e:
#             print("⚠️ Error:", e)

# if __name__ == "__main__":
#     run()



from db import create_tables
from crud import (add_user, get_users, update_user,
                  add_movie, get_movies, delete_movie,
                  book_movie, get_booking_details)
from search import search_users, search_movies, search_bookings
from file_io import (import_users_from_csv, import_movies_from_csv, import_bookings_from_csv,
                     export_to_csv, export_to_json)
from comparators import sort_records, compare_records
from generators import generate_users_csv, generate_movies_csv, generate_bookings_csv_from_db

DEFAULT_FIELDS = {
    "users":    ["id","name","email","phone"],
    "movies":   ["id","title","genre","duration"],
    "bookings": ["booking_id","user_id","user_name","user_email","movie_id","movie_title","movie_genre","duration","booking_date"],
}

def print_menu():
    print("\n🎭 THEATRE MANAGEMENT SYSTEM 🎬")
    print("1. Generate CSVs (users/movies), Import, then Generate+Import Bookings, Show all")
    print("2. View Users")
    print("3. View Movies")
    print("4. View Bookings")
    print("5. Add User")
    print("6. Add Movie")
    print("7. Book a Movie")
    print("8. Search Movies (Regex)")
    print("9. Search Bookings (Regex)")
    print("10. Export Selected (CSV/JSON)")
    print("11. Sort Movies by Duration (desc)")
    print("12. Compare Two Movies by ID")
    print("0. Exit")

def select_fields(entity: str):
    defaults = DEFAULT_FIELDS[entity]
    print(f"Available fields for {entity}: {', '.join(defaults)}")
    raw = input("Enter fields to export (comma-separated) or press Enter for defaults: ").strip()
    if not raw: return defaults
    requested = [f.strip() for f in raw.split(",") if f.strip()]
    return [f for f in requested if f in defaults] or defaults

def pick_records(entity: str):
    if entity == "users":
        allrecs = get_users(); key="id"; search_fn=search_users
    elif entity == "movies":
        allrecs = get_movies(); key="id"; search_fn=search_movies
    else:
        allrecs = get_booking_details(); key="booking_id"; search_fn=search_bookings

    print("Filter options: 1) All  2) By IDs  3) By Regex")
    opt = input("Choose filter [1/2/3]: ").strip() or "1"

    if opt == "1":
        return allrecs
    elif opt == "2":
        ids = input("Enter IDs (comma-separated): ")
        wanted = {int(i.strip()) for i in ids.split(",") if i.strip().isdigit()}
        return [r for r in allrecs if r.get(key) in wanted]
    elif opt == "3":
        pat = input("Enter regex pattern: ").strip()
        return search_fn(pat)
    else:
        return allrecs

def action_generate_import_show():
    u_csv = generate_users_csv("users.csv", count=int(input("How many users to generate? [default 10] ") or "10"))
    m_csv = generate_movies_csv("movies.csv", count=int(input("How many movies to generate? [default 10] ") or "10"))
    ui, ue = import_users_from_csv(u_csv); print(f"Users imported: {ui}, errors: {len(ue)}")
    mi, me = import_movies_from_csv(m_csv); print(f"Movies imported: {mi}, errors: {len(me)}")
    b_csv = generate_bookings_csv_from_db("bookings.csv", count=int(input("How many bookings to generate? [default 10] ") or "10"))
    bi, be = import_bookings_from_csv(b_csv); print(f"Bookings imported: {bi}, errors: {len(be)}")
    print("\n✅ USERS:"); [print(r) for r in get_users()]
    print("\n✅ MOVIES:"); [print(r) for r in get_movies()]
    print("\n✅ BOOKINGS:"); [print(r) for r in get_booking_details()]

def action_export_selected():
    ent = input("Export entity [users/movies/bookings]: ").strip().lower()
    if ent not in DEFAULT_FIELDS: 
        print("Invalid entity."); return
    fields = select_fields(ent)
    recs = pick_records(ent)
    base = input("Output base filename (no extension) [default export]: ").strip() or "export"
    if input("Write CSV? [y/N]: ").lower()=="y":
        export_to_csv(recs, f"{base}_{ent}.csv", fields); print(f"✅ CSV written: {base}_{ent}.csv")
    if input("Write JSON? [y/N]: ").lower()=="y":
        export_to_json(recs, f"{base}_{ent}.json", fields); print(f"✅ JSON written: {base}_{ent}.json")

def run():
    create_tables()
    while True:
        print_menu()
        choice = input("Enter choice: ").strip()
        try:
            if choice=="1": action_generate_import_show()
            elif choice=="2": [print(r) for r in get_users()]
            elif choice=="3": [print(r) for r in get_movies()]
            elif choice=="4": [print(r) for r in get_booking_details()]
            elif choice=="5": add_user(input("Name: "), input("Email: "), input("Phone: ")); print("✅ User added")
            # elif choice=="6": update_user(int(input("User ID: ")), input("New name: "), input("New email: "), input("New phone: ")); print("✅ User updated")
            elif choice=="6": add_movie(input("Title: "), input("Genre: "), int(input("Duration(min): "))); print("✅ Movie added")
            # elif choice=="8": delete_movie(int(input("Movie ID: "))); print("✅ Movie deleted")
            elif choice=="7": book_movie(int(input("User ID: ")), int(input("Movie ID: "))); print("✅ Booking added")
            # elif choice=="10": [print(r) for r in search_users(input("Regex: "))]
            elif choice=="8": [print(r) for r in search_movies(input("Regex: "))]
            elif choice=="9": [print(r) for r in search_bookings(input("Regex: "))]
            elif choice=="10": action_export_selected()
            elif choice=="11": [print(m) for m in sort_records(get_movies(),"duration",True)]
            elif choice=="12": 
                m1,m2=int(input("Movie ID 1: ")),int(input("Movie ID 2: "))
                m={x["id"]:x for x in get_movies()}
                print(compare_records(m.get(m1,{}),m.get(m2,{})))
            elif choice=="0": print("Goodbye 👋"); break
            else: print("❌ Invalid choice.")
        except Exception as e:
            print("⚠️ Error:", e)

if __name__=="__main__":
    run()
