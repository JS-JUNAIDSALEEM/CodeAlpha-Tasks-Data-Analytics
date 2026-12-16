
from textblob import TextBlob

reviews = [
    "This product is amazing",
    "I hate this product",
    "The product is okay",
    "I love this service",
    "This is very bad"
]

for review in reviews:

    analysis = TextBlob(review)
    score = analysis.sentiment.polarity

    if score > 0:
        sentiment = "Positive"

    elif score < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    print("Review:", review)
    print("Sentiment:", sentiment)
    print("--------------------")
