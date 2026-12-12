
import pandas as pd
import re
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation

def prepare_reviews(corpus_file):
    """
    Load and clean Airbnb reviews.

    Parameters:
        corpus_file (str): Path to the Airbnb reviews CSV file.

    Returns:
        dict: Cleaned reviews and cleaning statistics.
    """

    # 1. Load the dataset
    df = pd.read_csv(corpus_file)

    original_count = len(df)

    # 2. Check that the comments column exists
    if "comments" not in df.columns:
        raise ValueError("The dataset must contain a 'comments' column.")

    # 3. Remove reviews with missing or blank comments
    df = df.dropna(subset=["comments"])
    df["comments"] = df["comments"].astype(str).str.strip()
    df = df[df["comments"] != ""]

    after_missing_removal = len(df)

    # 4. Remove exact duplicate rows
    df = df.drop_duplicates()

    after_duplicates = len(df)

    # 5. Clean whitespace and line breaks
    df["comments"] = df["comments"].apply(
        lambda text: re.sub(r"\s+", " ", text).strip()
    )

    # 6. Remove any reviews that became blank
    df = df[df["comments"] != ""]

    # 7. Randomly sample up to 10,000 reviews
    if len(df) > 10000:
        df = df.sample(n=10000, random_state=42)

    # 8. Reset index
    df = df.reset_index(drop=True)

    cleaning_stats = {
        "original_reviews": original_count,
        "after_missing_removal": after_missing_removal,
        "after_duplicate_removal": after_duplicates,
        "final_reviews": len(df)
    }

    return {
        "reviews": df,
        "cleaning_stats": cleaning_stats
    }


from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def classify_sentiment(reviews):
    """
    Calculate VADER sentiment scores for Airbnb reviews.
    """

    analyzer = SentimentIntensityAnalyzer()

    sentiment_scores = reviews["comments"].apply(
        analyzer.polarity_scores
    )

    sentiments = pd.DataFrame(sentiment_scores.tolist())

    sentiments.insert(0, "review_index", reviews.index)

    return sentiments


def model_topics(reviews, num_topics, stopwords):
    """
    Discover recurring topics in Airbnb reviews using LDA.

    Parameters:
        reviews (pandas.DataFrame): Cleaned Airbnb reviews.
        num_topics (int): Number of topics to discover.
        stopwords (list): Words to exclude from topic modelling.

    Returns:
        dict: Topic keywords and review-topic proportions.
    """

    # 1. Extract review text
    review_text = reviews["comments"].fillna("").astype(str)

    # 2. Convert text into word-count features
    vectorizer = CountVectorizer(
        stop_words=stopwords,
        max_df=0.95,
        min_df=5,
        max_features=5000,
        ngram_range=(1, 2)
    )

    document_matrix = vectorizer.fit_transform(review_text)

    # 3. Train the LDA model
    lda = LatentDirichletAllocation(
        n_components=num_topics,
        random_state=42,
        learning_method="batch",
        max_iter=10
    )

    # 4. Calculate topic proportions for each review
    theta = lda.fit_transform(document_matrix)

    # 5. Extract the most important words for each topic
    feature_names = vectorizer.get_feature_names_out()

    topic_words = {}

    for topic_index, topic in enumerate(lda.components_):
        top_word_indices = topic.argsort()[-10:][::-1]

        topic_words[topic_index] = [
            feature_names[index]
            for index in top_word_indices
        ]

    return {
        "topic_words": topic_words,
        "theta": theta
    }
