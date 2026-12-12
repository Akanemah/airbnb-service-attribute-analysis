"""Append missing LDA topic-count experiments without making LLM calls."""

import hashlib
import inspect
import json
from pathlib import Path
import re
import time

import sklearn
import pandas as pd

import tools


def main():
    base = Path(__file__).resolve().parent
    # The user selected the current reviews.csv instead of restoring reviewsFull.csv.
    corpus = base / "data" / "reviews.csv"
    output = base / "topic_experiments.md"
    counts = [4, 6, 8, 10, 12, 15, 18]
    comments = pd.read_csv(corpus, usecols=["comments"])["comments"]
    stopwords = tools.build_stopwords(comments)
    settings = {
        "corpus": str(corpus),
        "corpus_sha256": hashlib.sha256(corpus.read_bytes()).hexdigest(),
        "prepare_reviews_sha256": hashlib.sha256(
            inspect.getsource(tools.prepare_reviews).encode("utf-8")).hexdigest(),
        "model_topics_sha256": hashlib.sha256(
            inspect.getsource(tools.model_topics).encode("utf-8")).hexdigest(),
        "build_stopwords_sha256": hashlib.sha256(
            inspect.getsource(tools.build_stopwords).encode("utf-8")).hexdigest(),
        "stopword_names": tools.STOPWORD_NAMES_FILE.read_text(encoding="utf-8").splitlines(),
        "name_detection": "At least 20 total occurrences; at least one noninitial "
                          "occurrence; capitalized in at least 90% of noninitial occurrences.",
        "sklearn_version": sklearn.__version__,
        "stopwords": stopwords,
        "vectorizer": {"max_df": 0.95, "min_df": 5, "max_features": 5000,
                       "ngram_range": [1, 2]},
        "lda": {"random_state": 42, "learning_method": "batch", "max_iter": 10},
        "sample_seed": 42,
    }
    fingerprint = hashlib.sha256(
        json.dumps(settings, sort_keys=True).encode("utf-8")).hexdigest()
    marker = f"<!-- configuration-sha256: {fingerprint} -->"
    existing = output.read_text(encoding="utf-8") if output.exists() else ""
    if output.exists() and marker not in existing:
        raise RuntimeError(
            "Existing topic_experiments.md has different or unknown provenance; "
            "refusing to overwrite it. Ask the user how to preserve it before rerunning.")
    completed = {int(value) for value in re.findall(r"^## (\d+) topics$", existing, re.M)}
    missing = [count for count in counts if count not in completed]
    if not missing:
        print("ALREADY DONE: current configuration covers", counts, flush=True)
        return
    start = time.perf_counter()
    print("Preparing reviews once:", corpus, flush=True)
    prepared = tools.prepare_reviews(str(corpus))
    reviews = prepared["reviews"]
    print("Cleaning counts:", prepared["cleaning_stats"], flush=True)
    if not output.exists():
        with output.open("x", encoding="utf-8") as report:
            report.write("# Topic count experiments\n\n" + marker + "\n\n")
            report.write("No LLM calls. Source: current data/reviews.csv, selected by the user. "
                         "All counts use the same cleaned reviews, vocabulary settings and seeds. "
                         "Top words alone do not establish an optimal count.\n\n")
            report.write("## Reproducibility\n\n```json\n" +
                         json.dumps(settings, indent=2) + "\n```\n\n")
            report.write("## Cleaning counts\n\n")
            for step, value in prepared["cleaning_stats"].items():
                report.write(f"- {step}: {value}\n")
            report.write("\n## Branching status\n\nThe Week 8 script exists at "
                         "../../W08/topic-branching/topic_branching.py. It has not been "
                         "adapted or run on this cleaned Airbnb corpus during these experiments. "
                         "Its existing caches and plot are not evidence for these results.\n\n")
    for count in missing:
        started = time.perf_counter()
        print(f"Fitting {count} topics...", flush=True)
        result = tools.model_topics(reviews, count, stopwords)
        elapsed = time.perf_counter() - started
        with output.open("a", encoding="utf-8") as report:
            report.write(f"## {count} topics\n\n")
            report.write(f"Reviews: {len(reviews)}; theta shape: {result['theta'].shape}; "
                         f"fit time: {elapsed:.2f} seconds.\n\n")
            for topic_id, words in result["topic_words"].items():
                report.write(f"- Topic {topic_id}: {', '.join(words)}\n")
            report.write("\n")
        completed.add(count)
        print(f"Saved {count} topics in {elapsed:.2f} seconds.", flush=True)
    print(f"Total elapsed: {time.perf_counter() - start:.2f} seconds.", flush=True)
    print("Counts in file:", sorted(completed), flush=True)


if __name__ == "__main__":
    main()
