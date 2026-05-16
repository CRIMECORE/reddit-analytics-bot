"""
Reddit Analytics Bot
Analyzes subreddits and suggests content strategy
"""

import praw
import os
from datetime import datetime


# ─── Config ───────────────────────────────────────────────
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = "RedditAnalyticsBot/1.0"


# ─── Reddit Client ────────────────────────────────────────
def get_reddit_client():
    return praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        user_agent=REDDIT_USER_AGENT,
    )


# ─── Analyze Subreddit ────────────────────────────────────
def analyze_subreddit(reddit, subreddit_name: str):
    """Get top posts and basic stats from a subreddit"""
    sub = reddit.subreddit(subreddit_name)

    top_posts = []
    for post in sub.top(time_filter="day", limit=10):
        top_posts.append({
            "title": post.title,
            "score": post.score,
            "num_comments": post.num_comments,
            "url": post.url,
            "created_utc": datetime.fromtimestamp(post.created_utc).isoformat(),
        })

    return {
        "name": sub.display_name,
        "subscribers": sub.subscribers,
        "description": sub.public_description,
        "rules": [rule.short_name for rule in sub.rules],
        "top_posts": top_posts,
    }


# ─── Find Relevant Subreddits ─────────────────────────────
def find_subreddits(reddit, query: str, limit: int = 10):
    """Search for subreddits relevant to a topic"""
    results = []
    for sub in reddit.subreddits.search(query, limit=limit):
        results.append({
            "name": sub.display_name,
            "subscribers": sub.subscribers,
            "description": sub.public_description,
        })
    return results


# ─── Main ─────────────────────────────────────────────────
if __name__ == "__main__":
    reddit = get_reddit_client()

    # Example: find subreddits for a topic
    topic = "cosplay"
    print(f"Finding subreddits for: {topic}")
    subs = find_subreddits(reddit, topic)
    for s in subs:
        print(f"r/{s['name']} — {s['subscribers']} subscribers")

    # Example: analyze a specific subreddit
    print("\nAnalyzing r/cosplay...")
    data = analyze_subreddit(reddit, "cosplay")
    print(f"Top post today: {data['top_posts'][0]['title']}")
