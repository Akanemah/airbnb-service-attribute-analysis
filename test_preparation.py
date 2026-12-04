
from airbnb_tools import prepare_reviews

# Load and clean the Airbnb dataset
result = prepare_reviews("data/reviews.csv")

# Extract the outputs
reviews = result["reviews"]
cleaning_stats = result["cleaning_stats"]

# Display cleaning results
print("\n--- DATA CLEANING SUMMARY ---")
for step, count in cleaning_stats.items():
    print(f"{step}: {count}")

# Display the first five cleaned reviews
print("\n--- FIRST FIVE REVIEWS ---")
print(reviews[["listing_id", "date", "comments"]].head())

# Basic validation checks
print("\n--- VALIDATION ---")
print("Number of reviews:", len(reviews))
print("Missing comments:", reviews["comments"].isna().sum())
print("Blank comments:", (reviews["comments"].str.strip() == "").sum())
print("Maximum sample size respected:", len(reviews) <= 10000)
