# Topic count experiments

<!-- configuration-sha256: 6f36050a3e0cbf281c6c79d6b8a45fc5aa5d1aa64d7928469a573369261dfdee -->

No LLM calls. Source: current data/reviews.csv, selected by the user. All counts use the same cleaned reviews, vocabulary settings and seeds. Top words alone do not establish an optimal count.

## Reproducibility

```json
{
  "corpus": "C:\\Users\\virae\\Downloads\\5301AProject\\Assign03_CustomerVoiceAnalysis_Airbnb\\airbnb-service-attribute-analysis\\data\\reviews.csv",
  "corpus_sha256": "45a8a22b9dca548d3c217a537e3ef5b87984376a1dad24f1547a556d5d438d35",
  "prepare_reviews_sha256": "802f2a79d6a9eb9e16e3be91842958b54711ebadb24a9235a31299cb379d1999",
  "model_topics_sha256": "099adc41c623311a4ce5b12c74d2413d3199ec52a0974111400fd99a38cbcfbd",
  "sklearn_version": "1.9.1",
  "stopwords": [
    "a",
    "about",
    "above",
    "across",
    "after",
    "afterwards",
    "again",
    "against",
    "airbnb",
    "all",
    "almost",
    "alone",
    "along",
    "already",
    "also",
    "although",
    "always",
    "am",
    "among",
    "amongst",
    "amoungst",
    "amount",
    "an",
    "and",
    "another",
    "any",
    "anyhow",
    "anyone",
    "anything",
    "anyway",
    "anywhere",
    "are",
    "around",
    "as",
    "at",
    "back",
    "be",
    "became",
    "because",
    "become",
    "becomes",
    "becoming",
    "been",
    "before",
    "beforehand",
    "behind",
    "being",
    "below",
    "beside",
    "besides",
    "between",
    "beyond",
    "bill",
    "both",
    "bottom",
    "but",
    "by",
    "call",
    "can",
    "cannot",
    "cant",
    "co",
    "con",
    "could",
    "couldnt",
    "cry",
    "de",
    "describe",
    "detail",
    "do",
    "done",
    "down",
    "due",
    "during",
    "each",
    "eg",
    "eight",
    "either",
    "eleven",
    "else",
    "elsewhere",
    "empty",
    "enough",
    "etc",
    "even",
    "ever",
    "every",
    "everyone",
    "everything",
    "everywhere",
    "except",
    "few",
    "fifteen",
    "fifty",
    "fill",
    "find",
    "fire",
    "first",
    "five",
    "for",
    "former",
    "formerly",
    "forty",
    "found",
    "four",
    "from",
    "front",
    "full",
    "further",
    "get",
    "give",
    "go",
    "had",
    "has",
    "hasnt",
    "have",
    "he",
    "hence",
    "her",
    "here",
    "hereafter",
    "hereby",
    "herein",
    "hereupon",
    "hers",
    "herself",
    "him",
    "himself",
    "his",
    "how",
    "however",
    "hundred",
    "i",
    "ie",
    "if",
    "in",
    "inc",
    "indeed",
    "interest",
    "into",
    "is",
    "it",
    "its",
    "itself",
    "keep",
    "last",
    "latter",
    "latterly",
    "least",
    "less",
    "ltd",
    "made",
    "many",
    "may",
    "me",
    "meanwhile",
    "might",
    "mill",
    "mine",
    "more",
    "moreover",
    "most",
    "mostly",
    "move",
    "much",
    "must",
    "my",
    "myself",
    "name",
    "namely",
    "neither",
    "never",
    "nevertheless",
    "next",
    "nine",
    "no",
    "nobody",
    "none",
    "noone",
    "nor",
    "not",
    "nothing",
    "now",
    "nowhere",
    "of",
    "off",
    "often",
    "on",
    "once",
    "one",
    "only",
    "onto",
    "or",
    "other",
    "others",
    "otherwise",
    "our",
    "ours",
    "ourselves",
    "out",
    "over",
    "own",
    "part",
    "per",
    "perhaps",
    "please",
    "put",
    "rather",
    "re",
    "same",
    "see",
    "seem",
    "seemed",
    "seeming",
    "seems",
    "serious",
    "several",
    "she",
    "should",
    "show",
    "side",
    "since",
    "sincere",
    "six",
    "sixty",
    "so",
    "some",
    "somehow",
    "someone",
    "something",
    "sometime",
    "sometimes",
    "somewhere",
    "stay",
    "stayed",
    "still",
    "such",
    "system",
    "take",
    "ten",
    "than",
    "that",
    "the",
    "their",
    "them",
    "themselves",
    "then",
    "thence",
    "there",
    "thereafter",
    "thereby",
    "therefore",
    "therein",
    "thereupon",
    "these",
    "they",
    "thick",
    "thin",
    "third",
    "this",
    "those",
    "though",
    "three",
    "through",
    "throughout",
    "thru",
    "thus",
    "to",
    "together",
    "too",
    "top",
    "toward",
    "towards",
    "twelve",
    "twenty",
    "two",
    "un",
    "under",
    "until",
    "up",
    "upon",
    "us",
    "very",
    "via",
    "was",
    "we",
    "well",
    "were",
    "what",
    "whatever",
    "when",
    "whence",
    "whenever",
    "where",
    "whereafter",
    "whereas",
    "whereby",
    "wherein",
    "whereupon",
    "wherever",
    "whether",
    "which",
    "while",
    "whither",
    "who",
    "whoever",
    "whole",
    "whom",
    "whose",
    "why",
    "will",
    "with",
    "within",
    "without",
    "would",
    "yet",
    "you",
    "your",
    "yours",
    "yourself",
    "yourselves"
  ],
  "vectorizer": {
    "max_df": 0.95,
    "min_df": 5,
    "max_features": 5000,
    "ngram_range": [
      1,
      2
    ]
  },
  "lda": {
    "random_state": 42,
    "learning_method": "batch",
    "max_iter": 10
  },
  "sample_seed": 42
}
```

## Cleaning counts

- original_reviews: 10156
- after_missing_removal: 10156
- after_html_cleanup: 10156
- after_duplicate_removal: 10098
- after_short_removal: 9693
- after_language_filter: 9006
- after_template_removal: 9006
- final_reviews: 9006

## Branching status

The Week 8 script exists at ../../W08/topic-branching/topic_branching.py. It has not been adapted or run on this cleaned Airbnb corpus during these experiments. Its existing caches and plot are not evidence for these results.

## 4 topics

Reviews: 9006; theta shape: (9006, 4); fit time: 36.55 seconds.

- Topic 0: place, great, home, toronto, amazing, host, recommend, beautiful, view, time
- Topic 1: great, location, apartment, host, place, clean, toronto, easy, check, great location
- Topic 2: place, good, walk, great, nice, house, downtown, close, toronto, subway
- Topic 3: great, place, nice, graeme, hosts, house, amy, room, friendly, really

## 6 topics

Reviews: 9006; theta shape: (9006, 6); fit time: 34.44 seconds.

- Topic 0: home, toronto, place, amazing, host, recommend, great, view, beautiful, time
- Topic 1: apartment, great, location, clean, toronto, host, easy, check, place, comfortable
- Topic 2: place, good, walk, house, downtown, toronto, room, subway, clean, just
- Topic 3: graeme, amy, room, house, hosts, great, friendly, lovely, home, clean
- Topic 4: place, great, clean, location, space, julie, definitely, wonderful, beautiful, comfortable
- Topic 5: great, place, nice, host, really, location, super, close, friendly, great location

## 8 topics

Reviews: 9006; theta shape: (9006, 8); fit time: 34.36 seconds.

- Topic 0: home, toronto, amazing, beautiful, place, view, time, recommend, feel, highly
- Topic 1: apartment, great, location, host, easy, check, clean, toronto, comfortable, parking
- Topic 2: good, walk, house, place, room, street, subway, just, toronto, downtown
- Topic 3: graeme, amy, house, room, hosts, lovely, friendly, home, great, amy graeme
- Topic 4: place, clean, hosts, great, julie, location, wonderful, hugh, beautiful, space
- Topic 5: place, great, really, host, nice, location, super, friendly, great place, recommend
- Topic 6: host, apartment, paul, clean, place, nice, toronto, great, helpful, loft
- Topic 7: great, place, location, toronto, clean, close, easy, recommend, definitely, host

## 10 topics

Reviews: 9006; theta shape: (9006, 10); fit time: 34.72 seconds.

- Topic 0: home, toronto, view, amazing, beautiful, highly, place, recommend, great, time
- Topic 1: apartment, great, location, host, easy, toronto, clean, parking, walking, excellent
- Topic 2: good, walk, house, room, place, subway, street, just, minutes, away
- Topic 3: graeme, amy, house, hosts, room, lovely, friendly, amy graeme, home, great
- Topic 4: place, hosts, julie, great, location, hugh, clean, beautiful, wonderful, julie hugh
- Topic 5: great, place, really, nice, host, location, great place, recommend, friendly, home
- Topic 6: host, great, location, space, apartment, loft, nice, exactly, definitely, robert
- Topic 7: great, place, location, easy, clean, close, toronto, check, nice, restaurants
- Topic 8: place, toronto, located, host, clean, time, denis, recommend, definitely, apartment
- Topic 9: paul, place, comfortable, clean, bed, toronto, nice, room, like, area

## 12 topics

Reviews: 9006; theta shape: (9006, 12); fit time: 33.95 seconds.

- Topic 0: toronto, amazing, time, great, highly, recommend, staying, place, experience, home
- Topic 1: apartment, great, location, easy, toronto, comfortable, street, host, parking, building
- Topic 2: good, walk, house, room, place, subway, station, minutes, street, away
- Topic 3: graeme, amy, hosts, house, room, lovely, friendly, great, amy graeme, home
- Topic 4: place, great, location, clean, zita, excellent, space, oron, perfect, definitely
- Topic 5: great, place, really, nice, location, host, great location, great place, place great, great host
- Topic 6: paul, apartment, nice, host, location, clean, great, enjoyed, exactly, really
- Topic 7: great, location, place, toronto, clean, close, easy, check, restaurants, definitely
- Topic 8: place, toronto, located, clean, denis, recommend, host, robert, apartment, time
- Topic 9: like, place, comfortable, bed, nice, room, clean, home, julie, toronto
- Topic 10: host, home, place, beautiful, amazing, definitely, wonderful, kind, loved, responsive
- Topic 11: lucille, lake, alan, beautiful, view, lucille alan, lovely, toronto, hosts, place

## 15 topics

Reviews: 9006; theta shape: (9006, 15); fit time: 33.55 seconds.

- Topic 0: highly, amazing, great, recommend, toronto, highly recommend, place, location, experience, staying
- Topic 1: apartment, great, location, parking, kitchen, easy, toronto, comfortable, clean, street
- Topic 2: good, house, room, walk, place, location, minutes, just, clean, downtown
- Topic 3: graeme, amy, room, house, hosts, friendly, amy graeme, lovely, great, home
- Topic 4: place, hosts, julie, clean, location, hugh, excellent, great, wonderful, julie hugh
- Topic 5: great, place, nice, really, location, great place, host, place great, great location, good
- Topic 6: location, host, great, apartment, convenient, nice, clean, accommodating, heart, space
- Topic 7: great, location, check, clean, easy, toronto, place, great location, condo, definitely
- Topic 8: place, toronto, located, clean, recommend, time, denis, apartment, andrew, staying
- Topic 9: paul, loft, clean, bed, comfortable, place, dave, like, toronto, nice
- Topic 10: host, place, beautiful, home, kind, amazing, wonderful, feel, needed, exactly
- Topic 11: lucille, lake, alan, beautiful, view, lucille alan, lovely, room, hosts, toronto
- Topic 12: place, apartment, nice, need, really, recommend, great, toronto, area, close
- Topic 13: great, home, host, place, robert, location, perfect, definitely, friendly, felt
- Topic 14: restaurants, great, walking, place, distance, shops, walking distance, close, public, bars

## 18 topics

Reviews: 9006; theta shape: (9006, 18); fit time: 34.35 seconds.

- Topic 0: highly, highly recommend, recommend, toronto, staying, amazing, great, experience, place, time
- Topic 1: apartment, location, great, clean, easy, toronto, needed, host, street, comfortable
- Topic 2: good, house, room, location, place, walk, kitchen, overall, clean, good location
- Topic 3: graeme, amy, hosts, house, room, amy graeme, lovely, friendly, graeme amy, home
- Topic 4: place, great, location, super, clean, great location, great place, host, place great, easy
- Topic 5: really, nice, place, great, really nice, just, host, enjoyed, really enjoyed, close
- Topic 6: paul, apartment, host, clean, convenient, great, location, place, nice, toronto
- Topic 7: great, nice, place, clean, location, room, subway, close, toronto, easy
- Topic 8: place, toronto, time, denis, located, clean, host, andrew, staying, great
- Topic 9: loft, bed, place, space, dave, comfortable, like, room, clean, nice
- Topic 10: host, place, beautiful, amazing, helpful, toronto, location, recommend, definitely, needed
- Topic 11: lucille, beautiful, lake, alan, view, lucille alan, hosts, room, home, lovely
- Topic 12: place, apartment, exactly, nice, quiet, comfortable, recommend, close, toronto, described
- Topic 13: home, robert, great, host, place, friendly, like, felt, feel, julie
- Topic 14: restaurants, great, shops, public, lots, place, close, walking, distance, bars
- Topic 15: condo, parking, zita, view, check, easy, toronto, downtown, place, great
- Topic 16: home, toronto, house, away, location, family, john, walking, brenda, place
- Topic 17: great, location, host, great location, pasqua, apartment, lovely, great host, clean, space

