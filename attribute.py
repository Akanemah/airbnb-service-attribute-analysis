"""Discover Airbnb service attributes and report associated review sentiment."""

import logging
from pathlib import Path
import sys

import numpy as np
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

BASE_DIR = Path(__file__).resolve().parent
# Support the Agora source checkout bundled with this project.
if (BASE_DIR / "agora" / "agora" / "__init__.py").is_file():
    sys.path.insert(0, str(BASE_DIR / "agora"))

from agora.agent import Blackboard, Controller
from agora.llm import ClaudeLLMProvider
from agora.logs import configure_logging
from agora.specs import load_agent
from agora.tools import tool
import tools

CLAUDE_HAIKU = "claude-haiku-4-5-20251001"
CLAUDE_SONNET = "claude-sonnet-4-5-20250929"

# The functions in tools.py are not decorated for Agora registration.
tool(tools.prepare_reviews)
tool(tools.model_topics)


def llm_lightweight(max_tokens=4096):
    return ClaudeLLMProvider(model=CLAUDE_HAIKU, max_tokens=max_tokens)


def llm_complex(max_tokens=4096):
    return ClaudeLLMProvider(model=CLAUDE_SONNET, max_tokens=max_tokens)


@tool
def classify_sentiment(reviews):
    """Return compound scores in input order, as required by the YAML agent."""
    if "comments" not in reviews.columns:
        raise ValueError("Reviews must have a comments column.")
    if not reviews["comments"].map(lambda text: isinstance(text, str)).all():
        raise ValueError("Review comments must all be text.")
    if reviews.empty:
        return []
    return tools.classify_sentiment(reviews)["compound"].tolist()


@tool
def calculate_attribute_sentiment(sentiments, theta, service_attributes):
    """Compute topic-weighted sentiment, prevalence, and the overall baseline."""
    scores = np.asarray(sentiments, dtype=float)
    weights = np.asarray(theta, dtype=float)
    if scores.ndim != 1 or scores.size == 0:
        raise ValueError("Sentiments must be a nonempty list of compound scores.")
    if weights.ndim != 2 or weights.shape[0] != scores.size or weights.shape[1] == 0:
        raise ValueError("Topic rows must align with sentiment rows.")
    if not np.isfinite(scores).all() or not np.isfinite(weights).all():
        raise ValueError("Scores and topic weights must be finite.")
    if (np.abs(scores) > 1).any():
        raise ValueError("Compound scores must be between -1 and 1.")
    if (weights < 0).any() or not np.allclose(weights.sum(axis=1), 1):
        raise ValueError("Topic weights must be nonnegative and sum to one per review.")
    overall = float(scores.mean())
    results = {}
    seen = set()
    for topic_id, attribute in service_attributes.items():
        index = int(topic_id)
        if str(index) != str(topic_id) or not 0 <= index < weights.shape[1] or index in seen:
            raise ValueError(f"Invalid or duplicate topic ID: {topic_id}")
        seen.add(index)
        topic_weights = weights[:, index]
        total = float(topic_weights.sum())
        sentiment = float(np.dot(topic_weights, scores) / total) if total else None
        results[topic_id] = {
            "attribute": attribute,
            "sentiment": sentiment,
            "share": total / scores.size,
            "sentiment_gap": sentiment - overall if sentiment is not None else None,
        }
    return {"attribute_sentiments": results, "overall_sentiment": overall}


def build_team(corpus_file=None, num_topics=15, stopwords=None):
    """Load the seven agent specifications in dependency order."""
    if isinstance(num_topics, bool) or not isinstance(num_topics, int) or num_topics < 1:
        raise ValueError("num_topics must be a positive integer.")
    corpus_path = Path(corpus_file) if corpus_file is not None else Path("data/reviews.csv")
    if not corpus_path.is_absolute():
        corpus_path = BASE_DIR / corpus_path
    if not corpus_path.is_file():
        raise FileNotFoundError(corpus_path)
    blackboard = Blackboard({
        "corpus_file": str(corpus_path),
        "num_topics": num_topics,
        "stopwords": sorted(ENGLISH_STOP_WORDS) if stopwords is None else list(stopwords),
    })
    controller = Controller(blackboard, "insights")
    for filename, provider in [
        ("data_preparation.yaml", None),
        ("topic_modeling.yaml", None),
        ("theme_labeler.yaml", llm_lightweight()),
        ("theme_screening.yaml", llm_lightweight()),
        ("sentiment_classifier.yaml", None),
        ("sentiment_by_attribute.yaml", None),
        ("host_report.yaml", llm_complex()),
    ]:
        agent = load_agent(BASE_DIR / "agents" / filename, provider)
        if filename == "host_report.yaml":
            # Agora supplies only input slots referenced by prompt placeholders.
            agent.prompt += (
                "\nService attributes: {service_attributes}\n"
                "Attribute sentiments: {attribute_sentiments}\n"
                "Overall sentiment: {overall_sentiment}\n"
            )
        controller.add_agent(agent)
    return blackboard, controller


def save_report(blackboard, output_file=None):
    """Write host insights and the results supporting them as UTF-8 Markdown."""
    insights = blackboard.get("insights")
    if insights is None:
        raise RuntimeError("The agent workflow did not produce insights.")
    output_path = Path(output_file) if output_file else BASE_DIR / "report.md"
    with output_path.open("w", encoding="utf-8") as report:
        report.write("# Airbnb host insights\n\n")
        for i, item in enumerate(insights, 1):
            report.write(f"{i}. {item['insight']}\n")
            report.write(f"   - Evidence: {item['evidence']}\n")
            report.write(f"   - Recommendation: {item['implication']}\n")
        report.write("\n# Analysis notes\n\n")
        report.write(f"Source: {blackboard.get('corpus_file')}\n\n")
        report.write(f"Topic count: {blackboard.get('num_topics')}. "
                     "This is a starting configuration, not an experimentally validated optimum.\n\n")
        report.write(f"Stop words: {', '.join(blackboard.get('stopwords', []))}\n\n")
        report.write("Cleaning uses tools.prepare_reviews: missing/blank comments, exact duplicate "
                     "rows, whitespace normalization, and sampling up to 10,000 reviews (seed 42). "
                     "It does not implement the YAML description's language, short-review, "
                     "or template exclusions.\n\n")
        for step, count in blackboard.get("cleaning_stats", {}).items():
            report.write(f"- {step}: {count}\n")
        report.write(f"\nOverall VADER compound sentiment: {blackboard.get('overall_sentiment')}\n\n")
        report.write("Attribute scores are whole-review sentiment weighted by topic proportions. "
                     "Shares are topic prevalence fractions, not explicit mention rates. "
                     "Accepted shares need not sum to one.\n\n")
        report.write("## Service attributes\n\n")
        for topic_id, result in blackboard.get("attribute_sentiments", {}).items():
            report.write(f"- Topic {topic_id} ({result['attribute']}): "
                         f"sentiment={result['sentiment']}, share={result['share']}, "
                         f"sentiment_gap={result['sentiment_gap']}\n")
        report.write("\n## Rejected topics\n\n")
        attributes = blackboard.get("attributes", {})
        rejected = blackboard.get("rejected_topics", {})
        for topic_id, reason in rejected.items():
            label = attributes.get(topic_id, attributes.get(str(topic_id), "Unknown topic"))
            report.write(f"- Topic {topic_id} ({label}): {reason}\n")
        if not rejected:
            report.write("No topics rejected.\n")
    return output_path


if __name__ == "__main__":
    log_dir = BASE_DIR / "logs"
    log_dir.mkdir(exist_ok=True)
    trace_file = log_dir / "trace.jsonl"
    trace_file.unlink(missing_ok=True)
    configure_logging(logging.INFO, trace_file=str(trace_file))
    blackboard, controller = build_team()
    controller.run()
    print("Report saved to:", save_report(blackboard))
