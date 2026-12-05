# sentiment_model.py - Dynamic placeholder sentiment analysis
import re


def _keyword_matches(keyword, text):
    """Match a keyword as a whole word or phrase (word-boundary aware).

    Plain substring matching misfires on short keywords: "ai" would match
    inside "said" or "available", inflating the positive score for ideas
    that never mention AI. Word boundaries keep matches precise, while
    still matching hyphenated uses like "AI-powered" and multi-word
    phrases like "data required".
    """
    pattern = r"\b" + re.escape(keyword.lower()) + r"\b"
    return re.search(pattern, text) is not None


def get_sentiment(text):
    """
    Returns a basic sentiment analysis based on keywords.
    Positive, Neutral, Negative sentiment with a score between 0 and 1.
    """
    text_lower = text.lower()

    # Define simple keyword-based scoring
    positive_keywords = ["ai", "innovative", "smart", "efficient", "personalized", "improve", "growth"]
    negative_keywords = ["problem", "risk", "challenge", "expensive", "dependency", "data required"]

    pos_score = sum([1 for word in positive_keywords if _keyword_matches(word, text_lower)])
    neg_score = sum([1 for word in negative_keywords if _keyword_matches(word, text_lower)])

    # Calculate final score (0 to 1), rounded to 2 decimals for display
    score = round(max(min((pos_score - neg_score) * 0.2 + 0.5, 1), 0), 2)

    if score > 0.6:
        sentiment = "Positive"
    elif score < 0.4:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return {"sentiment": sentiment, "score": score}
