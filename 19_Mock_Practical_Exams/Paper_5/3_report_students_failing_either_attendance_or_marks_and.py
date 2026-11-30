"""Report students failing either attendance or marks and count each failure reason.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    import pandas as pd
    frame = pd.DataFrame({'Name': ['Asha', 'Ravi', 'Nair', 'Das'], 'Attendance': [80, 65, 72, 90], 'Mark': [71, 52, 33, 30]})
    absence = frame['Attendance'] < 75
    low_mark = frame['Mark'] < 40
    status = np.select([absence & low_mark, absence, low_mark], ['Both', 'Attendance', 'Mark'], default='Pass')
    print(frame.assign(Status=status)['Status'].value_counts())

# Verified sample output:
# Status
# Pass          1
# Attendance    1
# Both          1
# Mark          1
# Name: count, dtype: int64
# Important functions:
# assign(Column=values) returns a DataFrame with the new or updated column.
