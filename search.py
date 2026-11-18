import logging
import re
from typing import Any, Callable, Dict, List, Optional, Union

# Configure logging for production visibility
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SearchError(Exception):
    """Custom exception raised when a search operation fails."""
    pass


class SearchService:
    """A comprehensive search service for filtering users, movies, and bookings

    using robust regular expression matching.
    """

    def __init__(
        self,
        users_fetcher: Callable[[], List[Dict[str, Any]]],
        movies_fetcher: Callable[[], List[Dict[str, Any]]],
        bookings_fetcher: Callable[[], List[Dict[str, Any]]],
    ) -> None:
        """Initializes the SearchService with dependency-injected CRUD fetchers."""
        self._get_users = users_fetcher
        self._get_movies = movies_fetcher
        self._get_bookings = bookings_fetcher

    @staticmethod
    def _regex_search_records(
        records: List[Dict[str, Any]],
        pattern: str,
        fields: List[str],
        ignore_case: bool = True,
    ) -> List[Dict[str, Any]]:
        """Core internal engine to perform regex searches across specified fields of a record list."""
        if not records:
            return []

        try:
            flags = re.IGNORECASE if ignore_case else 0
            compiled_regex = re.compile(pattern, flags)
        except re.error as e:
            logger.error(f"Invalid regex pattern provided: '{pattern}'. Error: {e}")
            raise SearchError(f"Invalid regex pattern: {e}") from e

        matched_records = []
        for record in records:
            matched = False
            for field in fields:
                value = record.get(field)
                if value is not None and compiled_regex.search(str(value)):
                    matched = True
                    break  # Stop checking other fields for this record once a match is found
            
            if matched:
                matched_records.append(record)

        logger.info(f"Search completed for pattern '{pattern}'. Found {len(matched_records)} matches.")
        return matched_records

    def search_users(self, pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        """Searches user records by name, email, or phone using a regex pattern."""
        try:
            users = self._get_users()
            return self._regex_search_records(
                records=users,
                pattern=pattern,
                fields=["name", "email", "phone"],
                ignore_case=ignore_case,
            )
        except Exception as e:
            logger.error(f"Failed to search users: {e}")
            raise SearchError(f"User search failed: {e}") from e

    def search_movies(self, pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        """Searches movie records by title or genre using a regex pattern."""
        try:
            movies = self._get_movies()
            return self._regex_search_records(
                records=movies,
                pattern=pattern,
                fields=["title", "genre"],
                ignore_case=ignore_case,
            )
        except Exception as e:
            logger.error(f"Failed to search movies: {e}")
            raise SearchError(f"Movie search failed: {e}") from e

    def search_bookings(self, pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        """Searches booking records by user name/email, movie title/genre, or booking date using a regex pattern."""
        try:
            bookings = self._get_bookings()
            return self._regex_search_records(
                records=bookings,
                pattern=pattern,
                fields=["user_name", "user_email", "movie_title", "movie_genre", "booking_date"],
                ignore_case=ignore_case,
            )
        except Exception as e:
            logger.error(f"Failed to search bookings: {e}")
            raise SearchError(f"Booking search failed: {e}") from e


# ==========================================
# Example Usage / Backward-Compatible Wrappers
# ==========================================
if __name__ == "__main__":
    from crud import get_booking_details, get_movies, get_users
    from validators import regex_search  # Keeping original import reference if needed

    # Instantiate the service
    search_service = SearchService(
        users_fetcher=get_users,
        movies_fetcher=get_movies,
        bookings_fetcher=get_booking_details,
    )

    # Expose clean functional aliases if global functions are preferred in your module
    def search_users(pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        return search_service.search_users(pattern, ignore_case)

    def search_movies(pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        return search_service.search_movies(pattern, ignore_case)

    def search_bookings(pattern: str, ignore_case: bool = True) -> List[Dict[str, Any]]:
        return search_service.search_bookings(pattern, ignore_case)
