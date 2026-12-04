from airbnb_tools import prepare_reviews, model_topics

# 1. Prepare the Airbnb reviews
result = prepare_reviews("data/reviews.csv")
reviews = result["reviews"]

# 2. Define the number of topics
num_topics = 8

# 3. Define additional stopwords
stopwords = [
    "airbnb", "stay", "stayed", "place",
    "would", "could", "really", "also",
    "one", "get", "us", "we"
]

# 4. Run LDA topic modelling
topic_results = model_topics(
    reviews,
    num_topics,
    stopwords
)

topic_words = topic_results["topic_words"]
theta = topic_results["theta"]

# 5. Display discovered topics
print("\n--- DISCOVERED TOPICS ---")

for topic_id, words in topic_words.items():
    print(f"\nTopic {topic_id + 1}: {', '.join(words)}")

# 6. Display theta information
print("\n--- TOPIC PROPORTIONS ---")
print("Theta shape:", theta.shape)
print("Number of reviews:", theta.shape[0])
print("Number of topics:", theta.shape[1])

print("\nFirst five reviews' topic proportions:")
print(theta[:5])

# 7. Validate topic proportions
print("\n--- VALIDATION ---")
print("All proportions are non-negative:", (theta >= 0).all())
print("Each review's topic proportions sum to 1:",
      abs(theta.sum(axis=1) - 1).max() < 0.0001)
