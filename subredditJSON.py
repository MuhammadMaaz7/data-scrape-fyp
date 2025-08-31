import requests
import json
import time

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def fetch_posts(subreddit, min_upvotes=50, min_comments=10, limit=20):
    print(f"\n🔍 Fetching posts from r/{subreddit}...")
    base_url = f"https://www.reddit.com/r/{subreddit}/.json"
    after = None
    posts = []

    while len(posts) < limit:
        url = f"{base_url}?limit=100"
        if after:
            url += f"&after={after}"
        res = requests.get(url, headers=HEADERS)

        if res.status_code != 200:
            print("⚠️ Error fetching posts:", res.status_code)
            break

        data = res.json()
        children = data["data"]["children"]
        after = data["data"]["after"]

        for child in children:
            post = child["data"]
            if post["score"] >= min_upvotes and post["num_comments"] >= min_comments:
                posts.append({
                    "id": post["id"],
                    "title": post["title"],
                    "selftext": post["selftext"],
                    "score": post["score"],
                    "num_comments": post["num_comments"],
                    "url": f"https://www.reddit.com{post['permalink']}",
                    "comments": []  # Will fill later
                })
                if len(posts) >= limit:
                    break

        if not after:
            break
        time.sleep(1)

    return posts

def fetch_comments(post_id, max_comments=10):
    url = f"https://www.reddit.com/comments/{post_id}.json"
    res = requests.get(url, headers=HEADERS)
    if res.status_code != 200:
        return []

    comments = []
    try:
        data = res.json()
        comment_list = data[1]['data']['children']
        for c in comment_list:
            if c['kind'] == 't1':
                comments.append(c['data']['body'])
            if len(comments) >= max_comments:
                break
    except:
        pass
    return comments

# ----------- USAGE -----------
subreddit = input("Enter subreddit name: ")
min_upvotes = int(input("Minimum upvotes: "))
min_comments = int(input("Minimum comments: "))
limit = int(input("How many posts to fetch (max): "))

posts = fetch_posts(subreddit, min_upvotes, min_comments, limit)

# Fetch comments for each post
print(f"\n🗨️ Fetching comments for {len(posts)} posts...")
for post in posts:
    post['comments'] = fetch_comments(post['id'])
    time.sleep(1)

# Save to JSON file
filename = f"{subreddit}_posts.json"
with open(filename, 'w', encoding='utf-8') as f:
    json.dump(posts, f, ensure_ascii=False, indent=2)

print(f"\n✅ Data saved to {filename}")
