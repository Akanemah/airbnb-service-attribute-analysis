# Topic count experiments

<!-- configuration-sha256: b01807bac091810e2112b3e26293637c379c6327c90a77e39452589326a302ce -->

No LLM calls. Source: current data/reviews.csv, selected by the user. All counts use the same cleaned reviews, vocabulary settings and seeds. Top words alone do not establish an optimal count.

## Reproducibility

```json
{
  "corpus": "C:\\Users\\virae\\Downloads\\5301AProject\\Assign03_CustomerVoiceAnalysis_Airbnb\\airbnb-service-attribute-analysis\\data\\reviews.csv",
  "corpus_sha256": "45a8a22b9dca548d3c217a537e3ef5b87984376a1dad24f1547a556d5d438d35",
  "prepare_reviews_sha256": "802f2a79d6a9eb9e16e3be91842958b54711ebadb24a9235a31299cb379d1999",
  "model_topics_sha256": "099adc41c623311a4ce5b12c74d2413d3199ec52a0974111400fd99a38cbcfbd",
  "build_stopwords_sha256": "523aaeab5036df0c4aa6cca456fd15be98e653d739e96af7ff9ca5d62f78e315",
  "stopword_names": [
    "alan",
    "allan",
    "alvaro",
    "amy",
    "andrew",
    "angela",
    "anju",
    "anne",
    "aufenthalt",
    "bloor",
    "bren",
    "brenda",
    "brent",
    "brett",
    "canada",
    "caroline",
    "chris",
    "cn",
    "danny",
    "dave",
    "david",
    "denis",
    "dennis",
    "dimitri",
    "dundas",
    "euge",
    "fabricio",
    "frank",
    "gloria",
    "grace",
    "graeme",
    "greg",
    "haus",
    "hugh",
    "ina",
    "inga",
    "italy",
    "james",
    "jays",
    "jerome",
    "jodi",
    "joe",
    "john",
    "jose",
    "jude",
    "julia",
    "julie",
    "karen",
    "katharine",
    "katie",
    "kc",
    "kensington",
    "kevin",
    "kristin",
    "kyle",
    "lage",
    "laurie",
    "lawrence",
    "liz",
    "louise",
    "lucille",
    "mable",
    "maeve",
    "margaret",
    "marie",
    "mario",
    "mark",
    "matt",
    "matthew",
    "melissa",
    "mindy",
    "nadia",
    "nena",
    "nick",
    "ontario",
    "oron",
    "pablo",
    "pasqua",
    "paul",
    "pere",
    "rahim",
    "raj",
    "rob",
    "robert",
    "roberts",
    "rogers",
    "sam",
    "sasha",
    "scarborough",
    "sharon",
    "starbucks",
    "stephen",
    "steve",
    "steven",
    "tim",
    "toronto",
    "ttc",
    "tyler",
    "tyrone",
    "union",
    "unterkunft",
    "urbano",
    "vinita",
    "wellesley",
    "wohnung",
    "yonge",
    "yorkville",
    "zimmer",
    "zita"
  ],
  "name_detection": "At least 20 total occurrences; at least one noninitial occurrence; capitalized in at least 90% of noninitial occurrences.",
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
    "alan",
    "all",
    "allan",
    "almost",
    "alone",
    "along",
    "already",
    "also",
    "although",
    "alvaro",
    "always",
    "am",
    "amazing",
    "among",
    "amongst",
    "amoungst",
    "amount",
    "amy",
    "an",
    "and",
    "andrew",
    "angela",
    "anju",
    "anne",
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
    "aufenthalt",
    "awesome",
    "back",
    "be",
    "beautiful",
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
    "best",
    "between",
    "beyond",
    "bill",
    "bloor",
    "both",
    "bottom",
    "bren",
    "brenda",
    "brent",
    "brett",
    "but",
    "by",
    "call",
    "can",
    "canada",
    "cannot",
    "cant",
    "caroline",
    "chris",
    "cn",
    "co",
    "con",
    "could",
    "couldnt",
    "cry",
    "danny",
    "dave",
    "david",
    "de",
    "definitely",
    "denis",
    "dennis",
    "describe",
    "detail",
    "dimitri",
    "do",
    "done",
    "down",
    "due",
    "dundas",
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
    "euge",
    "even",
    "ever",
    "every",
    "everyone",
    "everything",
    "everywhere",
    "excellent",
    "except",
    "fabricio",
    "fantastic",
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
    "frank",
    "from",
    "front",
    "full",
    "further",
    "get",
    "give",
    "gloria",
    "go",
    "good",
    "grace",
    "graeme",
    "great",
    "greg",
    "had",
    "has",
    "hasnt",
    "haus",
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
    "highly",
    "him",
    "himself",
    "his",
    "how",
    "however",
    "hugh",
    "hundred",
    "i",
    "ie",
    "if",
    "in",
    "ina",
    "inc",
    "indeed",
    "inga",
    "interest",
    "into",
    "is",
    "it",
    "italy",
    "its",
    "itself",
    "james",
    "jays",
    "jerome",
    "jodi",
    "joe",
    "john",
    "jose",
    "jude",
    "julia",
    "julie",
    "karen",
    "katharine",
    "katie",
    "kc",
    "keep",
    "kensington",
    "kevin",
    "kristin",
    "kyle",
    "lage",
    "last",
    "latter",
    "latterly",
    "laurie",
    "lawrence",
    "least",
    "less",
    "liz",
    "louise",
    "lovely",
    "ltd",
    "lucille",
    "mable",
    "made",
    "maeve",
    "many",
    "margaret",
    "marie",
    "mario",
    "mark",
    "matt",
    "matthew",
    "may",
    "me",
    "meanwhile",
    "melissa",
    "might",
    "mill",
    "mindy",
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
    "nadia",
    "name",
    "namely",
    "neither",
    "nena",
    "never",
    "nevertheless",
    "next",
    "nice",
    "nick",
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
    "ontario",
    "onto",
    "or",
    "oron",
    "other",
    "others",
    "otherwise",
    "our",
    "ours",
    "ourselves",
    "out",
    "over",
    "own",
    "pablo",
    "part",
    "pasqua",
    "paul",
    "per",
    "pere",
    "perfect",
    "perhaps",
    "place",
    "please",
    "put",
    "rahim",
    "raj",
    "rather",
    "re",
    "really",
    "recommend",
    "rob",
    "robert",
    "roberts",
    "rogers",
    "sam",
    "same",
    "sasha",
    "scarborough",
    "see",
    "seem",
    "seemed",
    "seeming",
    "seems",
    "serious",
    "several",
    "sharon",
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
    "starbucks",
    "stay",
    "stayed",
    "staying",
    "stephen",
    "steve",
    "steven",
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
    "tim",
    "to",
    "together",
    "too",
    "top",
    "toronto",
    "toward",
    "towards",
    "ttc",
    "twelve",
    "twenty",
    "two",
    "tyler",
    "tyrone",
    "un",
    "under",
    "union",
    "unterkunft",
    "until",
    "up",
    "upon",
    "urbano",
    "us",
    "very",
    "via",
    "vinita",
    "was",
    "we",
    "well",
    "wellesley",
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
    "wohnung",
    "wonderful",
    "would",
    "yet",
    "yonge",
    "yorkville",
    "you",
    "your",
    "yours",
    "yourself",
    "yourselves",
    "zimmer",
    "zita"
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

Reviews: 9006; theta shape: (9006, 4); fit time: 44.92 seconds.

- Topic 0: apartment, room, clean, comfortable, host, view, bed, location, kitchen, city
- Topic 1: home, location, host, feel, like, house, comfortable, time, felt, experience
- Topic 2: location, easy, restaurants, close, subway, walking, walk, clean, downtown, distance
- Topic 3: host, location, super, friendly, clean, helpful, time, loft, hosts, space

## 6 topics

Reviews: 9006; theta shape: (9006, 6); fit time: 42.69 seconds.

- Topic 0: room, comfortable, clean, host, view, bed, apartment, hosts, lake, house
- Topic 1: home, feel, like, location, host, felt, time, house, hosts, comfortable
- Topic 2: close, house, location, subway, easy, restaurants, clean, downtown, station, friendly
- Topic 3: super, host, friendly, helpful, location, time, loft, clean, hosts, space
- Topic 4: apartment, kitchen, street, clean, walking, area, restaurants, space, distance, time
- Topic 5: location, apartment, host, clean, easy, check, condo, quick, communication, view

## 8 topics

Reviews: 9006; theta shape: (9006, 8); fit time: 46.02 seconds.

- Topic 0: comfortable, room, clean, host, view, hosts, bed, lake, friendly, apartment
- Topic 1: home, feel, like, time, felt, host, house, comfortable, come, experience
- Topic 2: location, close, clean, easy, subway, house, friendly, station, host, walking
- Topic 3: host, super, location, loft, friendly, helpful, clean, time, accommodating, space
- Topic 4: apartment, walking, clean, distance, walking distance, time, check, kitchen, house, didn
- Topic 5: location, host, apartment, condo, clean, quick, communication, easy, located, check
- Topic 6: apartment, walk, restaurants, street, location, close, downtown, just, shops, comfortable
- Topic 7: hosts, room, location, house, home, friendly, recommendations, welcoming, helpful, right

## 10 topics

Reviews: 9006; theta shape: (9006, 10); fit time: 32.13 seconds.

- Topic 0: comfortable, host, room, view, clean, apartment, house, bed, lake, bathroom
- Topic 1: home, like, feel, felt, house, time, come, host, comfortable, location
- Topic 2: subway, close, location, walking, house, easy, station, distance, restaurants, walking distance
- Topic 3: super, host, loft, time, location, helpful, accommodating, clean, thanks, 10
- Topic 4: apartment, walking, clean, distance, walking distance, quiet, check, kitchen, parking, street
- Topic 5: location, apartment, located, host, condo, clean, quick, enjoyed, view, building
- Topic 6: apartment, walk, restaurants, street, location, just, shops, area, kitchen, downtown
- Topic 7: house, hosts, room, location, couldn, space, better, exactly, experience, comfortable
- Topic 8: location, clean, easy, check, host, communication, close, comfortable, downtown, convenient
- Topic 9: friendly, host, room, home, welcoming, hosts, helpful, comfortable, clean, cozy

## 12 topics

Reviews: 9006; theta shape: (9006, 12); fit time: 29.69 seconds.

- Topic 0: comfortable, host, clean, room, apartment, kind, public, bed, easy, transportation
- Topic 1: home, like, feel, felt, time, house, come, comfortable, like home, away
- Topic 2: subway, close, house, station, location, easy, walking, restaurants, friendly, distance
- Topic 3: super, host, loft, location, time, helpful, space, clean, thanks, accommodating
- Topic 4: walking, distance, walking distance, apartment, time, clean, house, needed, quiet, easy
- Topic 5: quick, location, apartment, located, exactly, host, communication, easy, respond, like
- Topic 6: walk, apartment, restaurants, street, shops, just, location, close, lots, downtown
- Topic 7: hosts, location, room, house, better, make, comfortable, couldn, helpful, experience
- Topic 8: location, clean, check, easy, responsive, host, close, downtown, view, thank
- Topic 9: friendly, home, welcoming, hosts, room, host, helpful, loved, gave, comfortable
- Topic 10: room, house, lake, view, clean, street, bathroom, bedroom, apartment, bit
- Topic 11: location, condo, host, apartment, building, parking, kitchen, unit, clean, overall

## 15 topics

Reviews: 9006; theta shape: (9006, 15); fit time: 22.63 seconds.

- Topic 0: host, comfortable, clean, public, room, easy, apartment, transportation, close, public transportation
- Topic 1: home, like, feel, felt, house, away, time, like home, host, felt like
- Topic 2: close, location, house, walking, subway, station, distance, walking distance, clean, restaurants
- Topic 3: super, host, friendly, helpful, location, clean, time, loft, thanks, super friendly
- Topic 4: apartment, walking, distance, walking distance, located, clean, restaurants, easy, house, quiet
- Topic 5: located, location, apartment, host, close, exactly, loft, clean, communication, quick
- Topic 6: walk, restaurants, apartment, street, just, shops, subway, downtown, location, minutes
- Topic 7: hosts, location, better, home, couldn, described, room, experience, exactly, house
- Topic 8: location, clean, easy, comfortable, downtown, room, close, host, convenient, quiet
- Topic 9: friendly, room, home, welcoming, hosts, comfortable, host, loved, neighborhood, clean
- Topic 10: lake, view, house, room, enjoyed, apartment, clean, bathroom, street, view lake
- Topic 11: location, condo, host, building, apartment, parking, kitchen, unit, clean, night
- Topic 12: room, time, area, house, host, comfortable, kitchen, location, need, just
- Topic 13: check, apartment, host, sure, needed, late, make, comfortable, went, time
- Topic 14: needed, city, time, instructions, space, host, clean, location, view, parking

## 18 topics

Reviews: 9006; theta shape: (9006, 18); fit time: 21.54 seconds.

- Topic 0: comfortable, room, clean, bed, view, host, hosts, lake, house, bathroom
- Topic 1: home, feel, like, felt, house, like home, time, warm, felt like, welcome
- Topic 2: easy, walking, close, house, subway, distance, location, walking distance, station, clean
- Topic 3: super, host, helpful, friendly, time, location, clean, accommodating, hosts, super friendly
- Topic 4: apartment, kitchen, walking, distance, walking distance, clean, quiet, need, food, house
- Topic 5: located, quick, exactly, host, respond, clean, like, pictures, quick respond, subway
- Topic 6: walk, just, apartment, restaurants, short, minutes, subway, minute, away, street
- Topic 7: location, hosts, better, couldn, experience, helpful, needed, ideal, room, expectations
- Topic 8: location, clean, easy, responsive, described, communication, check, central, comfortable, exactly
- Topic 9: friendly, room, hosts, welcoming, helpful, comfortable, host, clean, gave, tips
- Topic 10: street, lake, apartment, enjoyed, house, clean, view, downtown, suite, park
- Topic 11: location, condo, building, unit, host, parking, kitchen, apartment, street, amenities
- Topic 12: house, time, room, host, area, like, people, location, just, clean
- Topic 13: check, host, sure, make, apartment, time, late, needed, accommodating, went
- Topic 14: city, house, time, lot, things, hosts, needed, room, floor, night
- Topic 15: apartment, location, host, clean, city, apartment clean, parking, view, building, apartment location
- Topic 16: restaurants, close, loft, public, shops, space, home, lots, area, transit
- Topic 17: location, host, condo, clean, space, time, second, location host, room, experience

