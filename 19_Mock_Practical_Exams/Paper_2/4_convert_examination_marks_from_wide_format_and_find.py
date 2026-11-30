"""Convert examination marks from wide format and find the bottom subject for each student.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    marks = pd.DataFrame({'Student': ['Asha', 'Ravi'], 'Python': [82, 74], 'Math': [73, 81], 'SQL': [90, 59]})
    long = marks.melt(id_vars='Student', var_name='Subject', value_name='Score')
    print(long.loc[long.groupby('Student')['Score'].idxmin()].to_string(index=False))

# Verified sample output:
# Student Subject  Score
#    Asha    Math     73
#    Ravi     SQL     59
# Important functions:
# melt(id_vars=...) keeps identifier columns and stacks the other columns into rows.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
