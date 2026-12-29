"""Can a simple trick pick the right answer without understanding the question? 50% means the trick does not help.

usage: python baseline.py TOPIC_ONE.jsonl TOPIC_TWO.jsonl ...      needs scikit-learn
Each line is one question in the pool's format: prompt, truth, chosen (right answer), rejected (wrong answer).
"""
import collections, json, os, random, re, sys
from scipy.sparse import vstack
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import LogisticRegression

words = lambda s: collections.Counter(re.findall(r"\w+", s.lower()))
win = lambda a, b: 1 if a > b else 0.5 if a == b else 0          # a tie counts as half

def overlap(answer, reference):                                   # F1 of shared words
    a, r = words(answer), words(reference)
    return 2 * sum((a & r).values()) / max(1, sum(a.values()) + sum(r.values()))

def score(rows):
    """rows: list of (topic, question). Returns [(topic, n, shared words, longer, answers alone)], ALL first."""
    order = list(range(len(rows))); random.seed(1); random.shuffle(order)
    vec = HashingVectorizer(analyzer="char_wb", ngram_range=(1, 3), n_features=2**17)
    diff = vec.transform([q["chosen"] for _, q in rows]) - vec.transform([q["rejected"] for _, q in rows])
    alone = [0] * len(rows)
    for train, test in ((order[::2], order[1::2]), (order[1::2], order[::2])):   # learn on one half, test on the other
        model = LogisticRegression(max_iter=300, C=3, fit_intercept=False)
        model.fit(vstack([diff[train], -diff[train]]), [1] * len(train) + [0] * len(train))
        for i, z in zip(test, model.decision_function(diff[test])): alone[i] = win(z, 0)
    by = collections.defaultdict(list)
    for i, (topic, q) in enumerate(rows):
        r = (win(overlap(q["chosen"], q["truth"]), overlap(q["rejected"], q["truth"])), win(len(q["chosen"]), len(q["rejected"])), alone[i])
        by[topic].append(r); by["ALL"].append(r)
    return [(t, len(v), *(round(100 * sum(x[k] for x in v) / len(v), 1) for k in range(3))) for t, v in sorted(by.items(), key=lambda z: -len(z[1]))]

if __name__ == "__main__":
    data = [(os.path.basename(f)[:-6], json.loads(l)) for f in sys.argv[1:] for l in open(f, encoding="utf-8") if l.strip()]
    print("topic, questions, more shared words %, longer answer %, learned from the answers alone %")
    for row in score(data): print(*row, sep=", ")
