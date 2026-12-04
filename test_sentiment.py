
from airbnb_tools import prepare_reviews, classify_sentiment

# Prepare the reviews
result = prepare_reviews("data/reviews.csv")
reviews = result["reviews"]

# Calculate sentiment
sentiments = classify_sentiment(reviews)

# Display results
print("\n--- SENTIMENT RESULTS ---")
print(sentiments.head())

# Display average sentiment
print("\n--- AVERAGE SENTIMENT ---")
print(sentiments[["neg", "neu", "pos", "compound"]].mean())

# Classify reviews using compound scores
positive = (sentiments["compound"] >= 0.05).sum()
negative = (sentiments["compound"] <= -0.05).sum()
neutral = (
    (sentiments["compound"] > -0.05) &
    (sentiments["compound"] < 0.05)
).sum()

print("\n--- SENTIMENT DISTRIBUTION ---")
print("Positive:", positive)
print("Negative:", negative)
print("Neutral:", neutral)
print("Total:", len(sentiments))
