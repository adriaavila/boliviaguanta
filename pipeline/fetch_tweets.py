import tweepy
from config import TWITTER_BEARER_TOKEN
from datetime import datetime

def fetch_tweets(query, start_time, end_time, max_results=500):
    client = tweepy.Client(bearer_token=TWITTER_BEARER_TOKEN, wait_on_rate_limit=True)
    tweets = []
    paginator = tweepy.Paginator(
        client.search_all_tweets,
        query=query,
        start_time=start_time,
        end_time=end_time,
        tweet_fields=["id", "text", "created_at", "author_id", "geo"],
        max_results=max_results,
    )
    for page in paginator:
        if page.data:
            tweets.extend(page.data)
    return tweets

if __name__ == "__main__":
    # Example usage
    query = "bolivia elecciones lang:es"
    start_time = datetime(2024, 6, 1).isoformat("T") + "Z"
    end_time = datetime(2024, 6, 2).isoformat("T") + "Z"
    tweets = fetch_tweets(query, start_time, end_time)
    print(f"Fetched {len(tweets)} tweets.") 