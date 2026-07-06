import json
import os
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "anime_expert.db"
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = ROOT / "static"

ANIME_SEED_DATA = [
    {
        "title": "Attack on Titan",
        "genre": "Action, Dark Fantasy",
        "mood": "Intense, Dark",
        "themes": "Survival, Freedom",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 94,
        "year": 2013,
        "rating": 8.8,
        "synopsis": "Humans fight to survive while giant titans threaten their world.",
    },
    {
        "title": "Fullmetal Alchemist: Brotherhood",
        "genre": "Action, Adventure, Fantasy",
        "mood": "Epic, Emotional",
        "themes": "Brotherhood, Growth",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 64,
        "year": 2009,
        "rating": 9.1,
        "synopsis": "Two brothers search for the Philosopher's Stone after a forbidden experiment.",
    },
    {
        "title": "Death Note",
        "genre": "Mystery, Thriller, Psychological",
        "mood": "Dark, Suspenseful",
        "themes": "Justice, Power",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 37,
        "year": 2006,
        "rating": 8.9,
        "synopsis": "A notebook grants the power to kill, leading to a dangerous cat-and-mouse game.",
    },
    {
        "title": "Spy x Family",
        "genre": "Comedy, Action, Slice of Life",
        "mood": "Warm, Funny",
        "themes": "Family, Friendship",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 37,
        "year": 2022,
        "rating": 8.5,
        "synopsis": "A spy, an assassin, and a telepath form an unusual family.",
    },
    {
        "title": "Your Name",
        "genre": "Romance, Fantasy, Drama",
        "mood": "Emotional, Magical",
        "themes": "Love, Connection",
        "format": "Movie",
        "watch_time": "Medium",
        "episodes": 1,
        "year": 2016,
        "rating": 8.8,
        "synopsis": "Two teenagers swap bodies and discover a bond that changes both of their lives.",
    },
    {
        "title": "One Piece",
        "genre": "Adventure, Action, Fantasy",
        "mood": "Hopeful, Epic",
        "themes": "Friendship, Freedom",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 1100,
        "year": 1999,
        "rating": 8.7,
        "synopsis": "A young pirate dreams of becoming the King of the Pirates.",
    },
    {
        "title": "Demon Slayer",
        "genre": "Action, Adventure, Supernatural",
        "mood": "Emotional, Inspiring",
        "themes": "Family, Growth",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 44,
        "year": 2019,
        "rating": 8.7,
        "synopsis": "A boy joins a demon-slayer corps to save his sister and avenge his family.",
    },
    {
        "title": "Haikyuu!!",
        "genre": "Sports, Drama, Comedy",
        "mood": "Inspiring, Uplifting",
        "themes": "Teamwork, Growth",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 85,
        "year": 2014,
        "rating": 8.7,
        "synopsis": "A short volleyball player dreams of reaching greatness with his team.",
    },
    {
        "title": "Mob Psycho 100",
        "genre": "Action, Comedy, Supernatural",
        "mood": "Funny, Reflective",
        "themes": "Growth, Friendship",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 37,
        "year": 2016,
        "rating": 8.6,
        "synopsis": "A psychic teenager learns control while balancing everyday life and battles.",
    },
    {
        "title": "Naruto",
        "genre": "Action, Adventure, Shounen",
        "mood": "Energetic, Inspiring",
        "themes": "Growth, Friendship",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 720,
        "year": 2002,
        "rating": 8.3,
        "synopsis": "A young ninja aims to become the strongest and earn recognition from his village.",
    },
    {
        "title": "Bleach",
        "genre": "Action, Adventure, Supernatural",
        "mood": "Epic, Dramatic",
        "themes": "Friendship, Duty",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 366,
        "year": 2004,
        "rating": 7.9,
        "synopsis": "A teenager gains soul-reaper powers and enters a world of spirits and battles.",
    },
    {
        "title": "Tokyo Ghoul",
        "genre": "Action, Dark Fantasy, Thriller",
        "mood": "Dark, Intense",
        "themes": "Identity, Survival",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 48,
        "year": 2014,
        "rating": 7.8,
        "synopsis": "A college student becomes entangled in the dangerous world of ghouls.",
    },
    {
        "title": "March Comes in Like a Lion",
        "genre": "Drama, Slice of Life",
        "mood": "Calm, Emotional",
        "themes": "Healing, Growth",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 44,
        "year": 2016,
        "rating": 8.5,
        "synopsis": "A young shogi player struggles with loneliness and finds warmth in new friendships.",
    },
    {
        "title": "Jujutsu Kaisen",
        "genre": "Action, Supernatural, Fantasy",
        "mood": "Fast, Dark",
        "themes": "Friendship, Survival",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 47,
        "year": 2020,
        "rating": 8.6,
        "synopsis": "A student learns to fight curses after swallowing a dangerous artifact.",
    },
    {
        "title": "Weathering With You",
        "genre": "Romance, Fantasy, Drama",
        "mood": "Tender, Emotional",
        "themes": "Love, Hope",
        "format": "Movie",
        "watch_time": "Medium",
        "episodes": 1,
        "year": 2019,
        "rating": 8.3,
        "synopsis": "A girl with the ability to control the weather becomes entangled in a boy's life.",
    },
    {
        "title": "Parasyte",
        "genre": "Action, Horror, Psychological",
        "mood": "Dark, Creepy",
        "themes": "Identity, Survival",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 24,
        "year": 2014,
        "rating": 8.3,
        "synopsis": "A teenager survives after a parasitic alien enters his body.",
    },
    {
        "title": "Hunter x Hunter",
        "genre": "Action, Adventure, Fantasy",
        "mood": "Intense, Thoughtful",
        "themes": "Growth, Friendship",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 148,
        "year": 2011,
        "rating": 9.0,
        "synopsis": "A boy travels the world to become a Hunter and discover his purpose.",
    },
    {
        "title": "Steins;Gate",
        "genre": "Science Fiction, Thriller, Mystery",
        "mood": "Suspenseful, Mind-bending",
        "themes": "Time, Sacrifice",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 24,
        "year": 2011,
        "rating": 9.1,
        "synopsis": "A group of students discovers how to send messages to the past, leading to dangerous paradoxes.",
    },
    {
        "title": "Neon Genesis Evangelion",
        "genre": "Mecha, Psychological, Sci-Fi",
        "mood": "Dark, Philosophical",
        "themes": "Identity, Humanity",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 26,
        "year": 1995,
        "rating": 7.6,
        "synopsis": "Teenagers pilot giant robots to save humanity while grappling with internal struggles.",
    },
    {
        "title": "Classroom of the Elite",
        "genre": "School, Mystery, Drama",
        "mood": "Tense, Strategic",
        "themes": "Intellect, Manipulation",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 25,
        "year": 2017,
        "rating": 8.0,
        "synopsis": "A hidden genius navigates a prestigious school's complex political hierarchy.",
    },
    {
        "title": "Code Geass",
        "genre": "Mecha, Psychological, Sci-Fi",
        "mood": "Dark, Epic",
        "themes": "Power, Redemption",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 50,
        "year": 2006,
        "rating": 8.1,
        "synopsis": "A student gains the power to command anyone and leads a rebellion against an empire.",
    },
    {
        "title": "Sword Art Online",
        "genre": "Action, Adventure, Fantasy",
        "mood": "Thrilling, Romantic",
        "themes": "Survival, Love",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 97,
        "year": 2012,
        "rating": 7.5,
        "synopsis": "Players are trapped in a virtual reality game and must fight to survive and escape.",
    },
    {
        "title": "Vinland Saga",
        "genre": "Action, Adventure, Historical",
        "mood": "Epic, Contemplative",
        "themes": "Revenge, Redemption",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 48,
        "year": 2019,
        "rating": 8.9,
        "synopsis": "A Viking warrior seeks revenge across dangerous seas in the medieval world.",
    },
    {
        "title": "Chainsaw Man",
        "genre": "Action, Dark Fantasy, Horror",
        "mood": "Intense, Chaotic",
        "themes": "Power, Ambition",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 12,
        "year": 2022,
        "rating": 8.2,
        "synopsis": "A poor young man becomes a demon hunter after merging with a chainsaw-demon.",
    },
    {
        "title": "Ergo Proxy",
        "genre": "Sci-Fi, Dystopian, Psychological",
        "mood": "Dark, Philosophical",
        "themes": "Existence, Identity",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 23,
        "year": 2006,
        "rating": 7.8,
        "synopsis": "In a post-apocalyptic world, a girl and a Re-L android discover the truth about their world.",
    },
    {
        "title": "Psycho-Pass",
        "genre": "Sci-Fi, Thriller, Police",
        "mood": "Dark, Suspenseful",
        "themes": "Justice, Free Will",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 22,
        "year": 2012,
        "rating": 8.0,
        "synopsis": "In a dystopian society, an AI system monitors citizens' psyches to identify criminals.",
    },
    {
        "title": "Re:ZERO",
        "genre": "Fantasy, Thriller, Mystery",
        "mood": "Dark, Emotional",
        "themes": "Time, Love",
        "format": "TV",
        "watch_time": "Long",
        "episodes": 50,
        "year": 2016,
        "rating": 8.2,
        "synopsis": "A boy gains the ability to go back in time whenever he dies, facing tragedy repeatedly.",
    },
    {
        "title": "Toradora!",
        "genre": "Romance, Comedy, School",
        "mood": "Warm, Funny",
        "themes": "Love, Friendship",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 25,
        "year": 2008,
        "rating": 7.8,
        "synopsis": "Two teenagers who appear to be enemies help each other find love in hilarious ways.",
    },
    {
        "title": "A Silent Voice",
        "genre": "Romance, School, Drama",
        "mood": "Tender, Emotional",
        "themes": "Redemption, Communication",
        "format": "Movie",
        "watch_time": "Medium",
        "episodes": 1,
        "year": 2016,
        "rating": 8.5,
        "synopsis": "A bully seeks forgiveness from a deaf girl he tormented in childhood.",
    },
    {
        "title": "I Want to Eat Your Pancreas",
        "genre": "Romance, Drama, School",
        "mood": "Emotional, Bittersweet",
        "themes": "Love, Mortality",
        "format": "Movie",
        "watch_time": "Medium",
        "episodes": 1,
        "year": 2018,
        "rating": 8.1,
        "synopsis": "A boy and girl who is secretly ill form a deep connection as they spend their days together.",
    },
    {
        "title": "Carole & Tuesday",
        "genre": "Sci-Fi, Music, Drama",
        "mood": "Hopeful, Inspiring",
        "themes": "Dreams, Connection",
        "format": "TV",
        "watch_time": "Medium",
        "episodes": 24,
        "year": 2019,
        "rating": 7.4,
        "synopsis": "Two girls pursue their dreams of becoming musicians on Mars in a distant future.",
    },
]


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS anime (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT NOT NULL,
            mood TEXT NOT NULL,
            themes TEXT NOT NULL,
            format TEXT NOT NULL,
            watch_time TEXT NOT NULL,
            episodes INTEGER,
            year INTEGER,
            rating REAL,
            synopsis TEXT
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS rules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            criterion TEXT NOT NULL,
            value TEXT NOT NULL,
            score INTEGER NOT NULL,
            explanation TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def seed_db():
    conn = get_connection()
    if conn.execute("SELECT COUNT(*) FROM anime").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO anime (title, genre, mood, themes, format, watch_time, episodes, year, rating, synopsis) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (item["title"], item["genre"], item["mood"], item["themes"], item["format"], item["watch_time"], item["episodes"], item["year"], item["rating"], item["synopsis"])
                for item in ANIME_SEED_DATA
            ],
        )
    if conn.execute("SELECT COUNT(*) FROM rules").fetchone()[0] == 0:
        conn.executemany(
            "INSERT INTO rules (name, criterion, value, score, explanation) VALUES (?, ?, ?, ?, ?)",
            [
                ("genre-action", "genre", "Action", 6, "Action-heavy shows match your preference for fast-paced stories."),
                ("genre-romance", "genre", "Romance", 6, "Romance-focused shows are suitable for emotional and heartfelt experiences."),
                ("mood-dark", "mood", "Dark", 4, "You selected a darker mood, so serious and psychological anime fit well."),
                ("mood-chill", "mood", "Chill", 4, "You want a relaxed experience, so cozy and low-stress anime are a good match."),
                ("theme-growth", "theme", "Growth", 4, "Growth-themed stories often reward viewers who enjoy character development."),
                ("theme-friendship", "theme", "Friendship", 4, "Friendship stories are ideal if you enjoy warm and social narratives."),
                ("format-movie", "format", "Movie", 3, "Movies are a better fit when you want a shorter focused experience."),
                ("watch-long", "watch_time", "Long", 2, "Longer shows fit viewers who want a rich ongoing journey."),
                ("watch-short", "watch_time", "Short", 2, "Shorter options fit viewers who want a quick watch."),
            ],
        )
    conn.commit()
    conn.close()


def normalize(value):
    return (value or "").strip().lower()


def get_recommendations(preferences):
    conn = get_connection()
    animes = conn.execute("SELECT * FROM anime ORDER BY rating DESC").fetchall()
    scored_items = []
    for anime in animes:
        score = 0
        reasons = []
        anime_genres = [part.strip().lower() for part in anime["genre"].split(",") if part.strip()]
        anime_moods = [part.strip().lower() for part in anime["mood"].split(",") if part.strip()]
        anime_themes = [part.strip().lower() for part in anime["themes"].split(",") if part.strip()]

        selected_genre = normalize(preferences.get("genre", ""))
        if selected_genre and selected_genre in anime_genres:
            score += 6
            reasons.append(f"Genre match: {preferences['genre']}")

        selected_mood = normalize(preferences.get("mood", ""))
        if selected_mood and selected_mood in anime_moods:
            score += 4
            reasons.append(f"Mood match: {preferences['mood']}")

        selected_theme = normalize(preferences.get("theme", ""))
        if selected_theme and selected_theme in anime_themes:
            score += 4
            reasons.append(f"Theme match: {preferences['theme']}")

        selected_format = normalize(preferences.get("format", ""))
        if selected_format and selected_format == normalize(anime["format"]):
            score += 2
            reasons.append(f"Format match: {anime['format']}")

        selected_watch = normalize(preferences.get("watch_time", ""))
        if selected_watch and selected_watch == normalize(anime["watch_time"]):
            score += 2
            reasons.append(f"Watch time match: {anime['watch_time']}")

        score += float(anime["rating"])
        if not reasons:
            reasons.append("Popular recommendation based on overall quality")

        scored_items.append(
            {
                "id": anime["id"],
                "title": anime["title"],
                "genre": anime["genre"],
                "mood": anime["mood"],
                "themes": anime["themes"],
                "format": anime["format"],
                "watch_time": anime["watch_time"],
                "episodes": anime["episodes"],
                "year": anime["year"],
                "rating": anime["rating"],
                "synopsis": anime["synopsis"],
                "score": round(score, 2),
                "reasons": reasons,
            }
        )

    conn.close()
    scored_items.sort(key=lambda item: item["score"], reverse=True)
    return scored_items[:6]


class AnimeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        if path == "/":
            self.serve_file(TEMPLATES_DIR / "index.html", "text/html; charset=utf-8")
        elif path == "/style.css":
            self.serve_file(STATIC_DIR / "style.css", "text/css; charset=utf-8")
        elif path == "/app.js":
            self.serve_file(STATIC_DIR / "app.js", "application/javascript; charset=utf-8")
        elif path == "/stats":
            conn = get_connection()
            anime_count = conn.execute("SELECT COUNT(*) FROM anime").fetchone()[0]
            rules_count = conn.execute("SELECT COUNT(*) FROM rules").fetchone()[0]
            conn.close()
            stats = {"anime_count": anime_count, "rules_count": rules_count}
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(stats).encode("utf-8"))
        else:
            self.send_error(404, "Not Found")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/recommend":
            self.send_error(404, "Not Found")
            return
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        data = parse_qs(body, keep_blank_values=True)
        preferences = {
            "genre": data.get("genre", [""])[0],
            "mood": data.get("mood", [""])[0],
            "theme": data.get("theme", [""])[0],
            "format": data.get("format", [""])[0],
            "watch_time": data.get("watch_time", [""])[0],
        }
        recommendations = get_recommendations(preferences)
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps({"recommendations": recommendations}).encode("utf-8"))

    def serve_file(self, file_path, content_type):
        if file_path.exists():
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.end_headers()
            self.wfile.write(file_path.read_bytes())
        else:
            self.send_error(404, "Not Found")

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    init_db()
    seed_db()
    server = ThreadingHTTPServer(("0.0.0.0", 8000), AnimeHandler)
    print("Anime Expert running at http://127.0.0.1:8000")
    server.serve_forever()
