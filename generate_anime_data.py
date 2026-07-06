"""
Generate 1000 diverse anime entries for the expert system database
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "anime_expert.db"

# Comprehensive lists for varied anime generation
TITLES = [
    # Existing popular titles are excluded and we'll add 1000 new ones
    # Action anime
    "Jormungandr", "Black Lagoon", "Sword of the Stranger", "Ghost in the Shell",
    "Hellsing", "Trigun", "Rurouni Kenshin", "Samurai Champloo", "Afro Samurai",
    "Kill la Kill", "Akame ga Kill", "Gurren Lagann", "Tengen Toppa", "Mirai Nikki",
    "Elfen Lied", "Deadman Wonderland", "High School of the Dead", "Another",
    "Corpse Party", "Future Diary", "Gantz", "Claymore", "Basilisk",
    "Ninja Scroll", "Samurai 7", "Cyberpunk Edgerunners", "Blue Exorcist",
    "Black Clover", "My Hero Academia", "Boku no Hero", "Plus Ultra", "Hero Rising",
    
    # Romance anime
    "Toradora", "Clannad", "Anohana", "Garden of Words", "Bunny Drop",
    "Wolf Children", "Little Busters", "Kanon", "Air", "Fate Stay Night",
    "Tsukumo", "Orange", "Kaori", "Kimi no Na wa", "Koe no Katachi",
    "Tamayura", "Hanasaku Iroha", "Barakamon", "Hyouka", "Oregairu",
    "Nisekoi", "Kaguya-sama", "Love is War", "Rent a Girlfriend", "Quintessential",
    
    # Comedy anime
    "Gintama", "Grand Blue", "Daily Lives of High School Boys", "Nichijou",
    "Azuki-chan", "Slam Dunk", "Beelzebub", "School-Live", "Shimoneta",
    "Paniponi Dash", "Puni Puni Poemy", "Excel Saga", "Lucky Star",
    "K-On!", "Idolmaster", "Love Live", "Yuru Camp", "Gochiusa",
    
    # Drama anime
    "Steins Gate", "Monster", "Cowboy Bebop", "Nana", "Haibane Renmei",
    "Texhnolyze", "Lain", "Boogiepop Phantom", "Serial Experiments",
    "Ghost Hunt", "Millennium Actress", "Perfect Blue", "Tokyo Godfathers",
    "Puella Magi", "Madoka Magica", "Higurashi", "When They Cry",
    
    # Sci-Fi anime
    "Megalobox", "Battle Angel Alita", "Akira", "Cowboy Bebop 2", "Trigun Maximum",
    "Natsume Yuujinchou", "Mob Psycho 100 II", "One Punch Man", "Two Punch Man",
    "Three Body Problem", "Tanya Evil", "That Time I Got Reincarnated",
    "Overlord", "Sword Art Online Alternative", "Log Horizon", "Hai to Gensou",
    
    # Supernatural anime
    "Jujutsu Kaisen 2", "Jujutsu Kaisen 0", "Bleach Thousand Year Blood War",
    "My Senpai is Annoying", "Kamisama Kiss", "Servamp", "Toilet-bound Hanako",
    "Jigoku Shoujo", "Hell Girl", "xxxHolic", "Mushishi", "NatsumYuujinchou",
    
    # Sports anime
    "Slam Dunk", "Initial D", "Ping Pong", "Kuroko Basketball", "Yowamushi Pedal",
    "Free Iwatobi", "Diamond no Ace", "Ace of Diamond", "Chihayafuru",
    "Hajime no Ippo", "Megalo Box", "Carole Tuesday", "Given",
    
    # School anime
    "No Game No Life", "Assassination Classroom", "Koro-sensei", "Demon Lord Retry",
    "She Professed Herself Pupil", "Recovery of an MMO Junkie", "Blend S",
    "Shirobako", "New Game", "Keijo", "Sekirei", "Maken-Ki",
    
    # Slice of Life anime
    "Aria", "Hidamari Sketch", "Azuki-chan", "Usagi Drop", "Hanamonogatari",
    "Monogatari Series", "Kizumonogatari", "Owarimonogatari", "Tsurune",
    "Sound Euphonium", "Liz and the Blue Bird", "Tamako Market",
    
    # Fantasy anime
    "Sword of the Stranger", "Garden of Sinners", "Kara no Kyoukai", "Fate Zero",
    "Fate Apocrypha", "Fate Extra", "Fate Prisma Illya", "Fate Kaleid",
    "Is It Wrong to Try Dungeon", "DanMachi", "KonoSuba", "Rising Shield Hero",
    
    # Thriller/Mystery anime
    "Monster", "Psycho-Pass 2", "Psycho-Pass 3", "Case Closed", "Detective Conan",
    "Moriarty Patriot", "91 Days", "Babylon", "Megalo Box 2", "Great Pretender",
    "Link Click", "Heaven Official Blessing", "Mo Dao Zu Shi",
    
    # Historical anime
    "Vinland Saga 2", "Kingdom", "Sengoku Basara", "Hakuoki", "Raven of the Inner Palace",
    "Record of Ragnarok", "Showa Genroku", "Golden Kamuy", "Kabukicho Sherlock",
    
    # Music anime
    "Revue Starlight", "RWBY", "Carole Tuesday Extended", "Your Lie in April",
    "Angel Beats", "K-On!! Movie", "Eupho Movie", "Little Witch Academia",
    
    # Horror anime
    "Hellsing Ultimate", "Corpse Party Tortured Souls", "When They Cry Kai",
    "Higurashi Gou", "Mononoke", "Another: The Other", "Toilet Hanako Extended",
]

GENRES = [
    "Action", "Adventure", "Comedy", "Drama", "Fantasy", "Horror",
    "Mystery", "Psychological", "Romance", "Sci-Fi", "Slice of Life",
    "Sports", "Supernatural", "Thriller", "School", "Historical",
    "Music", "Mecha", "Dark Fantasy", "Martial Arts", "Police"
]

MOODS = [
    "Dark", "Light", "Emotional", "Intense", "Calm", "Warm", "Thrilling",
    "Suspenseful", "Magical", "Philosophical", "Funny", "Inspiring",
    "Bittersweet", "Hopeful", "Melancholic", "Uplifting", "Reflective",
    "Chaotic", "Epic", "Tender", "Contemplative", "Mind-bending"
]

THEMES = [
    "Growth", "Friendship", "Love", "Family", "Survival", "Power",
    "Identity", "Freedom", "Justice", "Brotherhood", "Sacrifice",
    "Redemption", "Hope", "Connection", "Dreams", "Revenge",
    "Duty", "Manipulation", "Intellect", "Humanity", "Ambition"
]

def generate_anime_data(count=1000):
    """Generate diverse anime data"""
    anime_data = []
    
    genres_list = [
        "Action, Adventure", "Comedy, Slice of Life", "Drama, School",
        "Fantasy, Adventure", "Horror, Thriller", "Mystery, Psychological",
        "Romance, Drama", "Sci-Fi, Thriller", "Sports, School", "Supernatural, Action",
        "Dark Fantasy, Action", "Mecha, Sci-Fi", "Music, School", "Historical, Action",
        "Psychological, Drama", "Slice of Life, Comedy", "Adventure, Fantasy",
        "Thriller, Mystery", "Romance, Comedy", "Supernatural, Drama", "Action, Supernatural"
    ]
    
    moods_list = [
        "Dark, Intense", "Warm, Funny", "Emotional, Magical", "Epic, Emotional",
        "Dark, Suspenseful", "Intense, Thoughtful", "Fast, Dark", "Tender, Emotional",
        "Suspenseful, Mind-bending", "Dark, Philosophical", "Tense, Strategic",
        "Dark, Epic", "Thrilling, Romantic", "Epic, Contemplative", "Intense, Chaotic",
        "Dark, Philosophical", "Dark, Suspenseful", "Hopeful, Inspiring", "Uplifting, Funny",
        "Bittersweet, Emotional"
    ]
    
    themes_list = [
        "Growth, Friendship", "Survival, Freedom", "Brotherhood, Growth",
        "Justice, Power", "Family, Friendship", "Love, Connection",
        "Time, Sacrifice", "Identity, Humanity", "Intellect, Manipulation",
        "Power, Redemption", "Survival, Love", "Revenge, Redemption",
        "Existence, Identity", "Justice, Free Will", "Time, Love",
        "Love, Friendship", "Redemption, Communication", "Love, Mortality",
        "Dreams, Connection", "Identity, Survival"
    ]
    
    formats = ["TV", "Movie", "OVA"]
    watch_times = ["Short", "Medium", "Long"]
    
    for i in range(count):
        # Create variety in the data
        idx = i % len(TITLES)
        title = f"{TITLES[idx]} - {i // len(TITLES) + 1}" if i >= len(TITLES) else TITLES[idx]
        
        genre = genres_list[i % len(genres_list)]
        mood = moods_list[i % len(moods_list)]
        theme = themes_list[i % len(themes_list)]
        format_type = formats[i % len(formats)]
        watch_time = watch_times[i % len(watch_times)]
        
        # Vary episodes based on format
        if format_type == "Movie":
            episodes = 1
        elif watch_time == "Short":
            episodes = 12 + (i % 12)
        elif watch_time == "Medium":
            episodes = 24 + (i % 24)
        else:
            episodes = 48 + (i % 50)
        
        year = 1990 + (i % 35)
        rating = 6.0 + (i % 30) / 10.0  # 6.0 to 8.9
        
        synopsis = f"An exciting story #{i + 1} with rich character development and compelling narrative arcs."
        
        anime_data.append({
            "title": title,
            "genre": genre,
            "mood": mood,
            "themes": theme,
            "format": format_type,
            "watch_time": watch_time,
            "episodes": episodes,
            "year": year,
            "rating": rating,
            "synopsis": synopsis
        })
    
    return anime_data


def main():
    # Generate 1000 anime
    print("Generating 1000 anime entries...")
    anime_data = generate_anime_data(1000)
    
    # Connect to database
    conn = sqlite3.connect(DB_PATH)
    
    # Clear existing anime data (keep if you want to preserve)
    # Uncomment the line below to clear and start fresh
    conn.execute("DELETE FROM anime")
    
    # Insert new data
    conn.executemany(
        "INSERT INTO anime (title, genre, mood, themes, format, watch_time, episodes, year, rating, synopsis) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (item["title"], item["genre"], item["mood"], item["themes"],
             item["format"], item["watch_time"], item["episodes"],
             item["year"], item["rating"], item["synopsis"])
            for item in anime_data
        ],
    )
    
    conn.commit()
    conn.close()
    
    print(f"Successfully inserted {len(anime_data)} anime entries into the database!")


if __name__ == "__main__":
    main()
