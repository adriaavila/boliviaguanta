import spacy
from textblob import TextBlob

nlp = spacy.load("es_core_news_sm")  # Spanish model

def analyze_tweet(text):
    doc = nlp(text)
    entities = [ent.text for ent in doc.ents]
    sentiment = TextBlob(text).sentiment.polarity  # Replace with transformers for better accuracy
    return {
        "entities": entities,
        "sentiment": sentiment,
    }

if __name__ == "__main__":
    sample_text = "El candidato habló sobre la economía y la democracia en Bolivia."
    result = analyze_tweet(sample_text)
    print(result) 