# Boliviaguanta Pipeline

## Setup

1. Create a Python virtual environment:
   ```sh
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

3. Create a `.env` file in this folder with:
   ```
   TWITTER_BEARER_TOKEN=your-twitter-bearer-token
   SUPABASE_URL=your-supabase-url
   SUPABASE_KEY=your-supabase-service-role-key
   ```

4. Download the spaCy Spanish model:
   ```sh
   python -m spacy download es_core_news_sm
   ```

## Usage

- Fetch tweets: `python fetch_tweets.py`
- Analyze a tweet: `python analyze_tweets.py`
- Upsert metrics: see `supabase_client.py`

## Notes
- You must have Academic Research access to Twitter API v2.
- The pipeline is modular: fetch, analyze, and upsert can be run separately or combined in a main script. 