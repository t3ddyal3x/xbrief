"""Paths, caps and run windows. One home for each setting."""

import json
import os
import pathlib

HOME = pathlib.Path.home()
DATA = pathlib.Path(os.environ.get("XBRIEF_DATA_DIR", HOME / "Data" / "xbrief-data"))
SECRETS = DATA / "secrets"
PROFILE = SECRETS / "brave"  # the job's own Brave profile: the X login lives here, never read by a session
RAW = DATA / "raw"  # one file a run, the feed pages as x.com downloaded them; kept RAW_KEEP_DAYS
LOGS = DATA / "logs"
VIDEOS = DATA / "videos"  # one file a long video: its transcript and summary (videos.py), kept for good
STATE = DATA / "state.json"  # the newest post the last good run reached
DB = DATA / "xbrief.db"  # every brief and every post read, kept for history and search (store.py)
LOCK = DATA / "run.lock"  # held by the one run going (flock), whoever started it
PROGRESS = DATA / "progress.json"  # what the run going (or the last one) is doing, for the page

HOST, PORT = "127.0.0.1", 8795  # the app (server.py), behind Caddy at xbrief.localhost

HOME_URL = os.environ.get("XBRIEF_HOME_URL", "https://x.com/home")
CLAUDE = os.environ.get("XBRIEF_CLAUDE", str(HOME / ".local" / "bin" / "claude"))
MODEL = os.environ.get("XBRIEF_MODEL") or "claude-opus-5-5"  # the writer: Opus (operator, 2026-10-12; never
# Sonnet); named, so it never follows the subscription's default

# The brief's focus: one subject the brief opens with, every story and thesis about it however small, under its own
# heading. `name` is the heading; `about` tells the writer what counts as the subject. None: no focus, the brief
# opens with the stories most people talked about.
FOCUS = {"name": "HYPE", "about": "HYPE (the token) and Hyperliquid (the exchange, its perps and spot, HyperEVM, "
                                  "HIP-3 markets, vaults and HLP, validators, the teams building on it)"}

# The sites tab (sites.py): public pages read once a day, direct, each new post summarised. A source lists its posts
# in an RSS feed, a sitemap, or the links of one page (`page`) (`match`: the part of a post's address that marks it
# as a post; for `page`, where its path starts).
# `x`: the people behind a source, by X handle (accounts the operator follows); the Sites page shows their posts
# from the Following tab's reads beside the source's write-ups, and never reads their profiles
SITES = [
    {"key": "sigil", "name": "Sigil Fund", "home": "https://www.sigilfund.com/insights",
     "list": "https://www.sigilfund.com/sitemap.xml", "kind": "sitemap", "match": "/blog/", "x": ["Fiskantes"]},
    {"key": "zeeprime", "name": "Zee Prime", "home": "https://zeeprime.capital/writing/",
     "list": "https://zeeprime.capital/rss/", "kind": "rss"},
    # Capriole moved its updates to Substack in May 2026 (capriole.com/update-70 says so); the feed carries each post whole
    {"key": "capriole", "name": "Capriole", "home": "https://caprioleio.substack.com/",
     "list": "https://caprioleio.substack.com/feed", "kind": "rss", "x": ["caprioleio"]},
    {"key": "evanss6", "name": "Evanss6", "home": "https://evanss6.substack.com/",
     "list": "https://evanss6.substack.com/feed", "kind": "rss", "x": ["Evan_ss6"]},
    {"key": "chumba", "name": "The Cookie Chumbles", "home": "https://chumbawamba22.substack.com/",
     "list": "https://chumbawamba22.substack.com/feed", "kind": "rss"},
    # fig and fidenza cut paid posts in the feed and on the page alike: a write-up covers the free part, and says so
    {"key": "fig", "name": "Yes, I give a fig", "home": "https://www.yesigiveafig.com/",
     "list": "https://www.yesigiveafig.com/feed", "kind": "rss", "x": ["profplum99"]},
    {"key": "fidenza", "name": "Fidenza Macro", "home": "https://www.fidenzamacro.com/",
     "list": "https://www.fidenzamacro.com/feed", "kind": "rss", "x": ["fidenzamacro"]},
    {"key": "visser", "name": "Jordi Visser", "home": "https://visserlabs.substack.com/",
     "list": "https://visserlabs.substack.com/feed", "kind": "rss", "x": ["jvisserlabs"]},
    # the site's own index.xml also lists /subscribe/ and /routine/; the posts section's feed holds only the essays
    {"key": "goodalexander", "name": "goodalexander", "home": "https://goodalexander.com/",
     "list": "https://goodalexander.com/posts/index.xml", "kind": "rss", "x": ["goodalexander"]},
    # his market notes ("Commentary") have no feed and are not in the sitemap; the home page links the newest four
    {"key": "goodalexander_notes", "name": "goodalexander commentary", "home": "https://goodalexander.com/#commentary",
     "list": "https://goodalexander.com/", "kind": "page", "match": "/commentary/", "x": ["goodalexander"],
     "group": "goodalexander"},  # shown under goodalexander on the Sites page, with his essays
]
SITE_MODEL = os.environ.get("XBRIEF_SITE_MODEL") or "claude-opus-5-5"  # Opus: Fable needs paid credits (operator, 2026-10-15)
SITES_LOCK = DATA / "sites.lock"  # held by the one site check going
SITES_AFTER = "07:00"  # the daily check runs at the first look after this, local time, once a day

RAW_KEEP_DAYS = 30
MAX_PAGES = 20  # hard cap a run: a Recent page holds ~85 entries, a day is ~5 pages (hand run 2026-10-12)
MAX_MINUTES = 40  # hard cap on one run's scrolling
LIMIT_WAIT_H = 6  # a writer stopped by Claude's usage limit waits for its reset, if it lifts within this, and writes again
VIDEO_MIN_S = 600  # a video is transcribed and summarised from 10 minutes long (operator, 2026-10-16)
MAX_VIDEOS = 12  # long videos a brief reads anew, newest post first; one read before is not counted (2026-12-08) (a morning held 6 on 2026-10-16)
FFMPEG = os.environ.get("XBRIEF_FFMPEG") or "/opt/homebrew/bin/ffmpeg"
YT_DLP = os.environ.get("XBRIEF_YT_DLP") or "/opt/homebrew/bin/yt-dlp"
MAX_ARTICLES = 12  # X Articles a run opens and reads whole, newest first (a day held 2 on 2026-10-15)
FIRST_RUN_HOURS = 24  # with no earlier run, read back this far (operator, 2026-10-12: a full day)

# Each scheduled run starts at a random minute inside its window, the laptop's own time. These are the
# defaults: the operator sets the windows, and turns the schedule on or off, on the page (store.settings).
WINDOWS = {"am": ("05:30", "07:30"), "pm": ("17:00", "20:00")}


def write_json(path: pathlib.Path, obj, **dumps_kw) -> None:
    """`obj` as JSON at `path`, whole or not at all: written beside it, then swapped in."""
    tmp = path.with_suffix(".part")
    tmp.write_text(json.dumps(obj, **dumps_kw))
    tmp.replace(path)


def read_json(path: pathlib.Path) -> dict:
    """The JSON at `path`; {} if it is missing or unreadable."""
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def ensure_dirs() -> None:
    for d in (DATA, RAW, LOGS):
        d.mkdir(parents=True, exist_ok=True)
    SECRETS.mkdir(parents=True, exist_ok=True)
    os.chmod(SECRETS, 0o700)
    os.chmod(DATA, 0o700)
