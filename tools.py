
import pandas as pd
import re
import langid
from collections import Counter
from pathlib import Path
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import CountVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import LatentDirichletAllocation

STOPWORD_NAMES_FILE = Path(__file__).resolve().parent / "stopword_names.txt"
PROTECTED_SERVICE_WORDS = {"wifi", "tv", "ac", "netflix", "bbq"}
CUSTOM_STOP_WORDS = {
    "airbnb", "stay", "stayed", "staying", "place", "toronto", "really", "us",
    "great", "good", "nice", "amazing", "perfect", "lovely", "wonderful",
    "fantastic", "excellent", "awesome", "recommend", "highly", "definitely",
    "best", "beautiful",
}


def build_stopwords(comments):
    """Build topic stop words and save corpus-derived proper-name candidates.

    Candidates have at least 20 total occurrences, at least one noninitial
    occurrence, and an uppercase first letter in at least 90% of noninitial
    occurrences. Sentence starts follow . ! ?, newlines and HTML paragraph
    breaks. Count alphabetic tokens of at least two letters, lowercased as in
    CountVectorizer. This heuristic can also identify place names or languages.
    Review text is never changed. An existing, different names file is preserved.
    """
    total = Counter()
    noninitial = Counter()
    capitalized = Counter()
    for comment in comments:
        if not isinstance(comment, str):
            continue
        text = re.sub(r"(?i)<br\s*/?>|</(?:p|div)\s*>", "\n", comment)
        text = re.sub(r"<[^>]*>", " ", text)
        for sentence in re.split(r"[.!?\r\n]+", text):
            for index, token in enumerate(re.findall(r"(?u)\b[^\W\d_]+\b", sentence)):
                word = token.lower()
                if len(word) < 2:
                    continue
                total[word] += 1
                if index > 0:
                    noninitial[word] += 1
                    capitalized[word] += int(token[0].isupper())
    names = sorted(word for word, count in total.items()
                   if count >= 20 and noninitial[word] > 0
                   and 10 * capitalized[word] >= 9 * noninitial[word]
                   and word not in PROTECTED_SERVICE_WORDS)
    contents = "".join(f"{name}\n" for name in names)
    if STOPWORD_NAMES_FILE.exists():
        if STOPWORD_NAMES_FILE.read_text(encoding="utf-8") != contents:
            raise FileExistsError(
                f"Preserving existing {STOPWORD_NAMES_FILE}; ask before replacing "
                "the names list for a different corpus or configuration.")
    else:
        with STOPWORD_NAMES_FILE.open("x", encoding="utf-8") as output:
            output.write(contents)
    return sorted((set(ENGLISH_STOP_WORDS) | CUSTOM_STOP_WORDS | set(names))
                  - PROTECTED_SERVICE_WORDS)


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

    cleaning_stats = {"original_reviews": len(df)}

    # 2. Check that the comments column exists
    if "comments" not in df.columns:
        raise ValueError("The dataset must contain a 'comments' column.")

    # 3. Remove reviews with missing or blank comments
    df = df.dropna(subset=["comments"]).copy()
    df["comments"] = df["comments"].astype(str).str.strip()
    df = df[df["comments"] != ""]

    cleaning_stats["after_missing_removal"] = len(df)

    # 4. Replace HTML tags with spaces, normalize whitespace, and drop blanks.
    df["comments"] = df["comments"].apply(
        lambda text: re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", text)).strip()
    )
    df = df[df["comments"] != ""].copy()
    cleaning_stats["after_html_cleanup"] = len(df)

    # 5. Compare normalized comment text, regardless of other row metadata.
    df = df.drop_duplicates(subset=["comments"]).copy()
    cleaning_stats["after_duplicate_removal"] = len(df)

    # 6. Retain reviews with at least five whitespace-separated words.
    df = df[df["comments"].str.split().str.len() >= 5].copy()
    cleaning_stats["after_short_removal"] = len(df)

    # 7. Classify before sampling so all eligible rows receive the same filters.
    languages = df["comments"].map(lambda text: langid.classify(text)[0])
    df = df[languages == "en"].copy()
    cleaning_stats["after_language_filter"] = len(df)

    # 8. Remove automated messages case-insensitively.
    templates = r"The host canceled this reservation|This is an automated posting"
    df = df[~df["comments"].str.contains(templates, case=False, regex=True)].copy()
    cleaning_stats["after_template_removal"] = len(df)

    # 9. Randomly sample up to 10,000 reviews.
    if len(df) > 10000:
        df = df.sample(n=10000, random_state=42)

    # 10. Reset index while preserving alignment for topics and sentiment.
    df = df.reset_index(drop=True)

    cleaning_stats["final_reviews"] = len(df)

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
