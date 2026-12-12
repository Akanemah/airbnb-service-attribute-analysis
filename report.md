# Airbnb host insights

1. Attribute 10, the single largest-share attribute in the table, has sentiment slightly below the overall sentiment, so it is a high-weight area to keep monitoring even though the gap is small.
   - Evidence: Attribute 10 (Location, cleanliness, and comfort): sentiment 0.8765486651567107, share 0.14729731456687822, sentiment_gap -0.00554458378843703. Overall sentiment: 0.8820932489451477. Its share is the largest of all 13 attributes; the next largest is attribute 3 at 0.08012585543487973. The gap is small, and the table does not show whether it is meaningful or what drives it. Below-average sentiment is not necessarily negative sentiment.
   - Recommendation: Consider a routine check of the basics this attribute groups together (location information, cleanliness and comfort items) so the listing keeps matching what guests find. Treat this as upkeep rather than a response to a confirmed problem.
2. Attributes 0 and 13 have the lowest sentiment scores in the table and sit clearly below the overall sentiment, though their shares are comparatively modest.
   - Evidence: Attribute 0 (Apartment location and transit access): sentiment 0.8352617914851209, share 0.053952118250418936, sentiment_gap -0.046831457460026815. Attribute 13 (Kitchen, parking, and facility amenities): sentiment 0.8421837920146596, share 0.03984943993511513, sentiment_gap -0.039909456930488085. Overall sentiment: 0.8820932489451477. All other attributes score 0.8576978608979312 or higher. These are the two largest negative gaps, but the table does not say why the scores are lower, and below-average is not necessarily negative.
   - Recommendation: Consider reviewing how the listing describes transit access and the kitchen, parking and facility amenities, and check that the descriptions and guest instructions are accurate and easy to find. Do this as a precaution, since the table does not show a specific problem.
3. Attribute 1 has below-overall sentiment together with one of the larger shares, which makes it a relatively weaker area that carries more weight than attributes 0 and 13.
   - Evidence: Attribute 1 (Walkable neighborhood with dining and cleanliness): sentiment 0.8576978608979312, share 0.07593093904260978, sentiment_gap -0.024395388047216526. Overall sentiment: 0.8820932489451477. Its share is the third largest in the table, behind attribute 10 (0.14729731456687822) and attribute 3 (0.08012585543487973). It is larger than the shares of attribute 0 (0.053952118250418936) and attribute 13 (0.03984943993511513). It has the third-lowest sentiment score. The table does not explain the lower score.
   - Recommendation: Consider checking that the listing's neighborhood description, including dining options and the surroundings, and the upkeep of the property are accurately presented. This is a precaution and does not assume a specific complaint.
4. Attributes 7, 2 and 5 have the three highest sentiment scores, all above the overall sentiment, and are strengths worth maintaining.
   - Evidence: Attribute 7 (Lake view and scenic surroundings): sentiment 0.9234687828394268, share 0.040556651470752894, sentiment_gap 0.04137553389427906. Attribute 2 (Host friendliness and local recommendations): sentiment 0.9002971624870362, share 0.06371688141826558, sentiment_gap 0.01820391354188844. Attribute 5 (Overall comfort and homey atmosphere): sentiment 0.8972786065074122, share 0.06420860610274987, sentiment_gap 0.015185357562264468. Overall sentiment: 0.8820932489451477. Attribute 7 has a relatively small share, so its high score reflects a smaller portion of the data.
   - Recommendation: Consider keeping up the host friendliness, local recommendations and homey touches that fall under these attributes, and keep featuring the scenery in the listing where it applies. This is a suggestion to preserve what appears to work, not a guarantee of better outcomes.
5. Attributes 3 and 11 are slightly above the overall sentiment and have comparatively large shares, so they are strengths with some weight.
   - Evidence: Attribute 3 (Room cleanliness and condition): sentiment 0.885689616967584, share 0.08012585543487973, sentiment_gap 0.003596368022436236. Attribute 11 (Host quality and location satisfaction): sentiment 0.889065574371193, share 0.07307558774353057, sentiment_gap 0.006972325426045312. Overall sentiment: 0.8820932489451477. Their shares are the second and fourth largest in the table (attribute 1 is third at 0.07593093904260978). The margins above overall are small, and the table does not establish whether they are meaningful.
   - Recommendation: Consider continuing the current cleaning and room-condition routine and the current standard of hosting, and using them as a baseline while addressing the lower-scoring attributes.

# Analysis notes

Source: C:\Users\virae\Downloads\5301AProject\Assign03_CustomerVoiceAnalysis_Airbnb\airbnb-service-attribute-analysis\data\reviews.csv

Topic count: 15. This is a starting configuration, not an experimentally validated optimum.

Stop words: a, about, above, across, after, afterwards, again, against, all, almost, alone, along, already, also, although, always, am, among, amongst, amoungst, amount, an, and, another, any, anyhow, anyone, anything, anyway, anywhere, are, around, as, at, back, be, became, because, become, becomes, becoming, been, before, beforehand, behind, being, below, beside, besides, between, beyond, bill, both, bottom, but, by, call, can, cannot, cant, co, con, could, couldnt, cry, de, describe, detail, do, done, down, due, during, each, eg, eight, either, eleven, else, elsewhere, empty, enough, etc, even, ever, every, everyone, everything, everywhere, except, few, fifteen, fifty, fill, find, fire, first, five, for, former, formerly, forty, found, four, from, front, full, further, get, give, go, had, has, hasnt, have, he, hence, her, here, hereafter, hereby, herein, hereupon, hers, herself, him, himself, his, how, however, hundred, i, ie, if, in, inc, indeed, interest, into, is, it, its, itself, keep, last, latter, latterly, least, less, ltd, made, many, may, me, meanwhile, might, mill, mine, more, moreover, most, mostly, move, much, must, my, myself, name, namely, neither, never, nevertheless, next, nine, no, nobody, none, noone, nor, not, nothing, now, nowhere, of, off, often, on, once, one, only, onto, or, other, others, otherwise, our, ours, ourselves, out, over, own, part, per, perhaps, please, put, rather, re, same, see, seem, seemed, seeming, seems, serious, several, she, should, show, side, since, sincere, six, sixty, so, some, somehow, someone, something, sometime, sometimes, somewhere, still, such, system, take, ten, than, that, the, their, them, themselves, then, thence, there, thereafter, thereby, therefore, therein, thereupon, these, they, thick, thin, third, this, those, though, three, through, throughout, thru, thus, to, together, too, top, toward, towards, twelve, twenty, two, un, under, until, up, upon, us, very, via, was, we, well, were, what, whatever, when, whence, whenever, where, whereafter, whereas, whereby, wherein, whereupon, wherever, whether, which, while, whither, who, whoever, whole, whom, whose, why, will, with, within, without, would, yet, you, your, yours, yourself, yourselves

Cleaning uses tools.prepare_reviews in order: missing/blank comments; HTML tag removal and whitespace normalization; duplicate comments; reviews with fewer than five words; non-English reviews detected by langid; automated cancellation/posting messages; sampling up to 10,000 reviews (seed 42); and index reset. Counts follow each filtering step.

- original_reviews: 10156
- after_missing_removal: 10156
- after_html_cleanup: 10156
- after_duplicate_removal: 10098
- after_short_removal: 9693
- after_language_filter: 9006
- after_template_removal: 9006
- final_reviews: 9006

Overall VADER compound sentiment: 0.8820932489451477

Attribute scores are whole-review sentiment weighted by topic proportions. Shares are topic prevalence fractions, not explicit mention rates. Accepted shares need not sum to one.

## Service attributes

- Topic 0 (Apartment location and transit access): sentiment=0.8352617914851209, share=0.053952118250418936, sentiment_gap=-0.046831457460026815
- Topic 1 (Walkable neighborhood with dining and cleanliness): sentiment=0.8576978608979312, share=0.07593093904260978, sentiment_gap=-0.024395388047216526
- Topic 2 (Host friendliness and local recommendations): sentiment=0.9002971624870362, share=0.06371688141826558, sentiment_gap=0.01820391354188844
- Topic 3 (Room cleanliness and condition): sentiment=0.885689616967584, share=0.08012585543487973, sentiment_gap=0.003596368022436236
- Topic 4 (Comfort and cleanliness): sentiment=0.8774898940817413, share=0.06524439258342228, sentiment_gap=-0.004603354863406461
- Topic 5 (Overall comfort and homey atmosphere): sentiment=0.8972786065074122, share=0.06420860610274987, sentiment_gap=0.015185357562264468
- Topic 7 (Lake view and scenic surroundings): sentiment=0.9234687828394268, share=0.040556651470752894, sentiment_gap=0.04137553389427906
- Topic 8 (Accessibility and convenient access): sentiment=0.8898385901892139, share=0.03706127795159663, sentiment_gap=0.007745341244066117
- Topic 10 (Location, cleanliness, and comfort): sentiment=0.8765486651567107, share=0.14729731456687822, sentiment_gap=-0.00554458378843703
- Topic 11 (Host quality and location satisfaction): sentiment=0.889065574371193, share=0.07307558774353057, sentiment_gap=0.006972325426045312
- Topic 12 (Host quality and venue atmosphere): sentiment=0.8913155541147493, share=0.06482319177653412, sentiment_gap=0.009222305169601541
- Topic 13 (Kitchen, parking, and facility amenities): sentiment=0.8421837920146596, share=0.03984943993511513, sentiment_gap=-0.039909456930488085
- Topic 14 (Host quality and location): sentiment=0.8773956818299777, share=0.049492485005069954, sentiment_gap=-0.004697567115169998

## Rejected topics

- Topic 6 (Location and recommendation value): Pure evaluative language ('great', 'highly recommend', 'perfect') without substantive service attribute words beyond generic location praise.
- Topic 9 (General accommodation quality): Generic and incoherent words ('like', 'really', '10') that do not coherently identify a specific service attribute.
