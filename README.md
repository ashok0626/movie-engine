# Telugu Movie Recommender (Streamlit + TMDB)

This is a simple Telugu movie recommendation app built with Streamlit.
It uses TF-IDF + cosine similarity for content-based recommendations and
TMDB API to fetch movie posters.

## Files

- `app.py` — main Streamlit app
- `telugu_movies.csv` — small Telugu movies dataset
- `requirements.txt` — Python dependencies

## How to run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Before running, create a `.streamlit/secrets.toml` file with:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

## Deploy on Streamlit Cloud

1. Push these files to a GitHub repository.
2. Go to https://share.streamlit.io and create a new app.
3. Select your repo and `app.py` as the entry file.
4. In Streamlit Cloud, open **Settings → Secrets** and add:

   ```toml
   TMDB_API_KEY = "YOUR_TMDB_API_KEY"
   ```

5. Deploy — your app URL will look like:
   `https://<your-username>-<repo-name>.streamlit.app`
