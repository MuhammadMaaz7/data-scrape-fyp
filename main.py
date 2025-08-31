import json
from scraper import scrape_subreddit
from datetime import datetime

def main():
    MAX_POSTS = 50
    subreddit = "FASTNU"
    sort = "top"
    timeframe = "month"
    after = None
    all_posts = []

    print("🚀 Starting scrape...")

    while len(all_posts) < MAX_POSTS:
        print(f"🔄 Fetching posts... after={after or 'initial'}")
        result = scrape_subreddit(subreddit, sort, timeframe, after)

        if not result or "posts" not in result:
            print("⚠️ No posts found, or API failed.")
            break

        posts = result["posts"]
        after = result.get("after")

        for post in posts:
            post_data = {
                "title": post.get("title"),
                "permalink": f"https://www.reddit.com{post.get('permalink')}",
                "ups": post.get("ups"),
                "downs": post.get("downs", 0),
                "author": post.get("author"),
                "subreddit": post.get("subreddit"),
                "created_utc": post.get("created_utc"),
                "created_at": datetime.utcfromtimestamp(post.get("created_utc")).isoformat(),
                "num_comments": post.get("num_comments"),
                "score": post.get("score"),
            }
            all_posts.append(post_data)

        if not after:
            break

        if len(all_posts) >= MAX_POSTS:
            all_posts = all_posts[:MAX_POSTS]
            break

    # Save to file
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(all_posts, f, indent=2)

    print(f"✅ Scraped {len(all_posts)} posts. Saved to output.json")

if __name__ == "__main__":
    main()
