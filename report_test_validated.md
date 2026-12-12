# Airbnb host insights

1. This is a practice recording with synthetic labels and a fake host report.
   - Evidence: No guest finding is asserted: this canned reply tests the recorder only and cannot support three distinct analytical findings.
   - Recommendation: Generate and verify a real report before using the analysis for host decisions.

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

- Topic 0 (Practice attribute 0): sentiment=0.8352617914851209, share=0.053952118250418936, sentiment_gap=-0.046831457460026815
- Topic 1 (Practice attribute 1): sentiment=0.8576978608979312, share=0.07593093904260978, sentiment_gap=-0.024395388047216526
- Topic 2 (Practice attribute 2): sentiment=0.9002971624870362, share=0.06371688141826558, sentiment_gap=0.01820391354188844
- Topic 3 (Practice attribute 3): sentiment=0.885689616967584, share=0.08012585543487973, sentiment_gap=0.003596368022436236
- Topic 4 (Practice attribute 4): sentiment=0.8774898940817413, share=0.06524439258342228, sentiment_gap=-0.004603354863406461
- Topic 5 (Practice attribute 5): sentiment=0.8972786065074122, share=0.06420860610274987, sentiment_gap=0.015185357562264468
- Topic 6 (Practice attribute 6): sentiment=0.9093609639443041, share=0.09557438934922792, sentiment_gap=0.027267714999156367
- Topic 7 (Practice attribute 7): sentiment=0.9234687828394268, share=0.040556651470752894, sentiment_gap=0.04137553389427906
- Topic 8 (Practice attribute 8): sentiment=0.8898385901892139, share=0.03706127795159663, sentiment_gap=0.007745341244066117
- Topic 9 (Practice attribute 9): sentiment=0.8661496388649464, share=0.049090869368948395, sentiment_gap=-0.015943610080201287
- Topic 10 (Practice attribute 10): sentiment=0.8765486651567107, share=0.14729731456687822, sentiment_gap=-0.00554458378843703
- Topic 11 (Practice attribute 11): sentiment=0.889065574371193, share=0.07307558774353057, sentiment_gap=0.006972325426045312
- Topic 12 (Practice attribute 12): sentiment=0.8913155541147493, share=0.06482319177653412, sentiment_gap=0.009222305169601541
- Topic 13 (Practice attribute 13): sentiment=0.8421837920146596, share=0.03984943993511513, sentiment_gap=-0.039909456930488085
- Topic 14 (Practice attribute 14): sentiment=0.8773956818299777, share=0.049492485005069954, sentiment_gap=-0.004697567115169998

## Rejected topics

No topics rejected.
