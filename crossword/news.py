"""One day's edition from the Guardian Content API (or an explicitly passed synthetic fixture)."""
import hashlib, html, json, os, re, time, urllib.error, urllib.parse, urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

from . import config

API = "https://content.guardianapis.com/search"
SECTION_TOPIC = {
    "sport": "sports", "football": "sports",
    **dict.fromkeys(["film", "music", "tv-and-radio", "stage", "culture", "games", "books",
                     "artanddesign"], "entertainment"),
    **dict.fromkeys(["politics", "business", "technology", "world", "uk-news", "us-news",
                     "australia-news", "global-development", "money", "media"], "current_affairs"),
    **dict.fromkeys(["science", "environment", "education", "society", "travel", "food",
                     "lifeandstyle"], "other"),
}
# quizzes, letters, live blogs and round-ups: nothing in them is one story of the day
SKIP_HEADLINE = re.compile(r"\b(quiz|crossword|obituary|corrections and clarifications|as it happened|"
                           r"in pictures)\b|\| letters|[-–] live|\bbriefing:|\bfirst thing:", re.I)
# the sections the assignment names for each reader come before the rest of that topic
CORE_SECTIONS = {"football", "film", "music", "tv-and-radio", "politics", "business", "technology"}
MIN_BODY_WORDS = 150  # shorter pieces are captions and teasers


def _get(params, tries=5):
    key = os.environ.get("GUARDIAN_API_KEY")  # may be absent where a proxy adds the header
    request = urllib.request.Request(API + "?" + urllib.parse.urlencode(params),
                                     headers={"api-key": key} if key else {})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)["response"]
        except urllib.error.HTTPError as exc:
            if exc.code in (401, 403):
                raise SystemExit("the Guardian API refused the key: set GUARDIAN_API_KEY (free at "
                                 "https://open-platform.theguardian.com/access/)") from exc
            if exc.code not in (429, 500, 502, 503) or attempt == tries - 1:
                raise
        except urllib.error.URLError:
            if attempt == tries - 1:
                raise
        time.sleep(2 ** (attempt + 1))


def fetch_raw(day):
    params = {"from-date": day, "to-date": day,
              "use-date": "published", "show-fields": "bodyText,trailText,headline",
              "show-tags": "keyword,tone", "page-size": 50, "order-by": "oldest"}
    results, page = [], 1
    while True:
        response = _get({**params, "page": page})
        results += response["results"]
        if page >= response["pages"]:
            return results
        page += 1
        time.sleep(1.1)


def to_article(item, day):
    """Guardian result -> article dict, or None if it should not be in an edition."""
    fields = item.get("fields", {})
    topic = SECTION_TOPIC.get(item.get("sectionId"))
    headline = fields.get("headline") or item.get("webTitle", "")
    words = fields.get("bodyText", "").split()
    if (item.get("type") != "article" or not topic or len(words) < MIN_BODY_WORDS
            or item.get("webPublicationDate", "")[:10] != day
            or SKIP_HEADLINE.search(headline)):
        return None
    tags = {t.get("id") for t in item.get("tags", [])}
    return {"topic": topic, "section": item["sectionId"], "headline": headline,
            "trail": html.unescape(re.sub(r"<[^>]+>", "", fields.get("trailText", ""))),
            "body": " ".join(words), "length": len(words),
            "url": item["webUrl"], "published_date": day,
            "core": item["sectionId"] in CORE_SECTIONS or "sport/cricket" in tags,
            "is_news": bool(tags & {"tone/news", "tone/matchreports"})}


def balance(articles):
    """Deterministic balanced pick: news stories from the core sections first, then other core
    pieces (reviews, features), then news from related sections; longer stories break ties."""
    edition = []
    for topic, cap in config.EDITION_CAPS.items():
        pool = sorted((a for a in articles if a["topic"] == topic),
                      key=lambda a: (not a["core"], not a["is_news"], -a["length"], a["url"]))
        edition += pool[:cap]
    edition.sort(key=lambda a: hashlib.sha256(a["url"].encode()).hexdigest())  # mix topics, stably
    for i, article in enumerate(edition, 1):
        article["id"] = f"a{i:02d}"
    return edition


def load_edition(day, data_dir, fixture=None):
    date.fromisoformat(day)
    if fixture:
        data = json.loads(Path(fixture).read_text(encoding="utf-8"))
        articles = [{**a, "published_date": day} for a in data["articles"]]
        return {"date": day, "synthetic": True, "articles": articles}
    path = Path(data_dir) / "editions" / f"{day}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    if day >= datetime.now(timezone.utc).date().isoformat():
        raise ValueError(f"{day} is not over yet (UTC); its edition would be incomplete")
    raw = fetch_raw(day)
    usable = [a for a in (to_article(r, day) for r in raw) if a]
    articles = balance(usable)
    print(f"{day}: {len(raw)} items published, {len(usable)} usable stories, {len(articles)} in the edition")
    if len(articles) < config.MIN_ARTICLES:
        raise ValueError(f"only {len(articles)} usable articles for {day}")
    edition = {"date": day, "synthetic": False, "articles": articles}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(edition, indent=1, ensure_ascii=False), encoding="utf-8")
    return edition
