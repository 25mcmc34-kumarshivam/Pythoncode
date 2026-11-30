"""Track hospital ward occupancy and identify the earliest busiest date.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    audit = pd.DataFrame({'Day': ['2026-03-01', '2026-03-01', '2026-03-02', '2026-03-02'], 'Ward': ['A', 'B', 'A', 'B'], 'Beds': [3, 4, 1, 6]})
    audit['Day'] = pd.to_datetime(audit['Day'])
    occupied = audit.groupby('Day')['Beds'].sum()
    print(occupied.idxmax().date(), occupied.max())

# Verified sample output:
# 2026-03-01 7
# Important functions:
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
