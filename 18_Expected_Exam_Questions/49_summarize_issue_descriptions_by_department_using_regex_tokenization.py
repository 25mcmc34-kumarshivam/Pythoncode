"""Summarize issue descriptions by department using regex tokenization and one count per document.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    from nltk.tokenize import RegexpTokenizer
    issues = pd.DataFrame({'Dept': ['IT', 'IT', 'HR'], 'Text': ['Network error error', 'Network slow', 'Payroll error']})
    tokenizer = RegexpTokenizer(r'[a-z]+')
    issues['Word'] = issues['Text'].map(lambda text: sorted(set(tokenizer.tokenize(text.lower()))))
    print(issues.explode('Word').groupby(['Dept', 'Word']).size())

# Verified sample output:
# Dept  Word
# HR    error      1
#       payroll    1
# IT    error      1
#       network    2
#       slow       1
# dtype: int64
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# tokenize(text) splits text according to the selected tokenization rule.
