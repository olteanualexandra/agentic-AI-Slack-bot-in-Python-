import os

from pathlib import Path
from pypdf import PdfReader
from commands import list_topic_files

HOME_PATH = os.getenv("HOME_PATH")

TEXT_TYPES = ["", ".txt", ".md"]
PDF_TYPES = [".pdf"]
import requests

TMDB_API_KEY = os.getenv("TMDB_API_KEY")
BASE_URL = "https://api.themoviedb.org/3"

# Extended genre map
GENRE_MAP = {
    "action": 28,
    "adventure": 12,
    "animation": 16,
    "comedy": 35,
    "crime": 80,
    "documentary": 99,
    "drama": 18,
    "fantasy": 14,
    "history": 36,
    "horror": 27,
    "music": 10402,
    "mystery": 9648,
    "romance": 10749,
    "sci-fi": 878,
    "science fiction": 878,
    "thriller": 53,
    "war": 10752,
    "western": 37,
    "family": 10751,
}


def parse_preferences(preferences: str) -> dict:
    """
    Parse a free-form preference string into structured filters.
    Supports: genre names, year ranges (e.g. '2010s', 'after 2020'),
    min rating (e.g. 'rating 7'), language (e.g. 'french').
    """
    prefs = preferences.lower()
    result = {
        "genre_ids": [],
        "min_year": None,
        "max_year": None,
        "min_rating": 6.5,
        "language": None,
    }

    for genre, gid in GENRE_MAP.items():
        if genre in prefs:
            result["genre_ids"].append(gid)

    # Year hints
    if "2020s" in prefs or "recent" in prefs or "new" in prefs:
        result["min_year"] = 2020
    elif "2010s" in prefs:
        result["min_year"] = 2010
        result["max_year"] = 2019
    elif "2000s" in prefs:
        result["min_year"] = 2000
        result["max_year"] = 2009
    elif "classic" in prefs or "old" in prefs:
        result["max_year"] = 1990
        result["min_rating"] = 7.0

    if "after 2020" in prefs:
        result["min_year"] = 2021
    if "after 2015" in prefs:
        result["min_year"] = 2016
    if "after 2010" in prefs:
        result["min_year"] = 2011

    # Explicit rating filter
    for word in prefs.split():
        if word.replace(".", "").isdigit():
            val = float(word)
            if 1 <= val <= 10:
                result["min_rating"] = val
                break

    # Language hints
    lang_map = {
        "french": "fr",
        "spanish": "es",
        "italian": "it",
        "german": "de",
        "japanese": "ja",
        "korean": "ko",
        "portuguese": "pt",
        "hindi": "hi",
    }
    for lang, code in lang_map.items():
        if lang in prefs:
            result["language"] = code
            break

    return result


def fetch_movies(params: dict, limit: int = 7) -> list[dict]:
    """Hit the TMDB discover endpoint and return raw movie dicts."""
    try:
        response = requests.get(
            f"{BASE_URL}/discover/movie",
            params={**params, "api_key": TMDB_API_KEY},
            timeout=8,
        )
        response.raise_for_status()
        return response.json().get("results", [])[:limit]
    except Exception as e:
        print(f"[TMDB] fetch error: {e}")
        return []


def format_movie(movie: dict) -> str:
    title = movie.get("title", "Unknown")
    year = (movie.get("release_date") or "")[:4]
    rating = movie.get("vote_average", 0)
    overview = (movie.get("overview") or "")[:120]
    year_str = f" ({year})" if year else ""
    overview_str = f"\n   _{overview}…_" if overview else ""
    return f"• *{title}*{year_str} ⭐ {rating:.1f}{overview_str}"


def recommend_movies(user_id: str, preferences: str = "") -> str:
    """
    Return a formatted Slack-friendly movie recommendation list.
    Falls back to trending if no useful preferences are given.
    """
    try:
        prefs = parse_preferences(preferences)

        if prefs["genre_ids"] or prefs["min_year"] or prefs["language"]:
            params = {
                "sort_by": "vote_average.desc",
                "vote_count.gte": 500,
                "vote_average.gte": prefs["min_rating"],
            }
            if prefs["genre_ids"]:
                params["with_genres"] = ",".join(str(g) for g in prefs["genre_ids"])
            if prefs["min_year"]:
                params["primary_release_date.gte"] = f"{prefs['min_year']}-01-01"
            if prefs["max_year"]:
                params["primary_release_date.lte"] = f"{prefs['max_year']}-12-31"
            if prefs["language"]:
                params["with_original_language"] = prefs["language"]

            movies = fetch_movies(params)

            # If strict filters yield nothing, relax vote_average threshold
            if not movies:
                params.pop("vote_average.gte", None)
                movies = fetch_movies(params)
        else:
            # Trending fallback
            try:
                resp = requests.get(
                    f"{BASE_URL}/trending/movie/week",
                    params={"api_key": TMDB_API_KEY},
                    timeout=8,
                )
                resp.raise_for_status()
                movies = resp.json().get("results", [])[:7]
            except Exception as e:
                print(f"[TMDB] trending error: {e}")
                movies = []

        if not movies:
            return "😕 Couldn't find movies matching those preferences. Try different genres or criteria!"

        header = (
            f"🎬 *Movie recommendations" +
            (f" for '{preferences}'" if preferences.strip() else " — trending this week") +
            "*\n"
        )
        lines = [format_movie(m) for m in movies]
        return header + "\n".join(lines)

    except Exception as e:
        print(f"[recommend_movies] error: {e}")
        return "Error fetching recommendations. Please try again."


# ── File reading helpers ──────────────────────────────────────────────────────

def read_text_file(path):
    return path.read_text(encoding="utf-8")


def read_pdf_file(path):
    reader = PdfReader(str(path))
    pages_text = [page.extract_text() or "" for page in reader.pages]
    return "\n\n".join(pages_text)


def read_files(user_id, topic, files):
    topic_path = os.path.join(HOME_PATH, user_id, topic)
    contents = []

    for file in files:
        file_path = os.path.join(topic_path, file)

        if os.path.isfile(file_path):
            path = Path(file_path)
            extension = path.suffix.lower()

            if extension in TEXT_TYPES:
                contents.append(read_text_file(path))
            elif extension in PDF_TYPES:
                contents.append(read_pdf_file(path))
            else:
                contents.append("FILE_TYPE_NOT_SUPPORTED")
        else:
            contents.append("FILE_NOT_FOUND")

    return contents


# ── Tool dispatcher ───────────────────────────────────────────────────────────

def handle_tool_request(user_id, request):
    parsed_request = request.split(":")
    requested_tool = parsed_request[1]

    tool_response = "NOT_SUPPORTED"

    if requested_tool == "LIST_FILES":
        topic = parsed_request[2]
        tool_response = list_topic_files(user_id, topic)
    elif requested_tool == "READ_FILES":
        topic = parsed_request[2]
        files = parsed_request[3].split(",")
        tool_response = read_files(user_id, topic, files)
    elif requested_tool == "RECOMMEND_MOVIES":
        preferences = parsed_request[2] if len(parsed_request) > 2 else ""
        tool_response = recommend_movies(user_id, preferences)

    return f"TOOL_RESPONSE:{requested_tool}:{tool_response}"