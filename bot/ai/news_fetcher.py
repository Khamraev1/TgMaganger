import requests
import random

# Spaceflight News API (Free/Public)
API_URL = "https://api.spaceflightnewsapi.net/v4/articles"

def fetch_space_news(limit=5):
    """
    Fetches the latest space news articles.
    """
    try:
        response = requests.get(API_URL, params={"limit": limit, "ordering": "-published_at"})
        response.raise_for_status()
        data = response.json()
        return data.get("results", [])
    except Exception as e:
        print(f"Error fetching news: {e}")
        return []

def get_latest_news_formatted():
    """
    Returns a formatted string of a random recent news article.
    """
    articles = fetch_space_news()
    if not articles:
        return None
        
    article = random.choice(articles)
    title = article.get('title', 'Unknown News')
    url = article.get('url', '')
    summary = article.get('summary', '')
    
    return (
        f"🗞️ *Latest Space News*\n\n"
        f"**{title}**\n\n"
        f"{summary[:150]}...\n"
        f"[Read More]({url})"
    )
