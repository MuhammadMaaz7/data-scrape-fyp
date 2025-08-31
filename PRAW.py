import praw

reddit = praw.Reddit(
    client_id="jyvnBZS_QWkWXxiEXhZGVw",
    client_secret="DtC8OF4CeOE-ub8A9oALKOj_WAlDag",
    user_agent="RedditScraper by /u/Select_Sail_9875 ",
    username="Select_Sail_9875 ",
    password="July(2004)"
)

# Test authorization
try:
    print("Logged in as:", reddit.user.me())
except Exception as e:
    print("❌ Authorization failed:", e)


# --- User input ---
subreddit_name = input("Enter subreddit name: ")
min_upvotes = int(input("Minimum upvotes? "))
min_comments = int(input("Minimum number of comments? "))
limit = int(input("How many posts to fetch? "))

# --- Fetch posts ---
subreddit = reddit.subreddit(subreddit_name)
posts_data = []

print(f"\n🔍 Fetching posts from r/{subreddit_name}...")

for submission in subreddit.hot(limit=limit):  # You can change to .new, .top, etc.
    if submission.score < min_upvotes or submission.num_comments < min_comments:
        continue

    print(f"\n📝 Title: {submission.title}")
    print(f"🔗 URL: {submission.url}")
    print(f"👍 Upvotes: {submission.score} | 💬 Comments: {submission.num_comments}")

    # Fetch all comments
    submission.comments.replace_more(limit=None)  # Expand all "MoreComments"
    all_comments = [comment.body for comment in submission.comments.list()]

    print(f"🗨️ Extracted {len(all_comments)} comments.")

    posts_data.append({
        "title": submission.title,
        "url": submission.url,
        "score": submission.score,
        "num_comments": submission.num_comments,
        "selftext": submission.selftext,
        "comments": all_comments
    })

# --- Save to JSON file ---
import json
filename = f"{subreddit_name}_filtered_posts.json"
with open(filename, 'w', encoding='utf-8') as f:
    json.dump(posts_data, f, ensure_ascii=False, indent=2)

print(f"\n✅ Done! Saved {len(posts_data)} posts to {filename}")
