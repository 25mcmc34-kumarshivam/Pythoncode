"""Summarize a batch of JSON marks while reporting malformed rows.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import json
    raw = ['{"mark": 75}', '{"name": "Asha"}', '{"mark": "bad"}', '[', '{"mark": 35}']
    scores = []
    for line, entry in enumerate(raw, 1):
        try:
            scores.append(int(json.loads(entry)['mark']))
        except (ValueError, KeyError, TypeError) as error:
            print(line, type(error).__name__)
    print(sum(scores) / len(scores))

# Verified sample output:
# 2 KeyError
# 3 ValueError
# 4 JSONDecodeError
# 55.0
# Important functions:
# enumerate(iterable, start=0) yields an index beside each value.
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
