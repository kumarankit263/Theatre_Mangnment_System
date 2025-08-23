from validators import regex_search
from crud import get_users, get_movies, get_booking_details

def search_users(pattern, ignore_case=True):
    return regex_search(get_users(), pattern, ["name", "email", "phone"], ignore_case)

def search_movies(pattern, ignore_case=True):
    return regex_search(get_movies(), pattern, ["title", "genre"], ignore_case)

def search_bookings(pattern, ignore_case=True):
    return regex_search(get_booking_details(), pattern,
                        ["user_name", "user_email", "movie_title", "movie_genre", "booking_date"],
                        ignore_case)
