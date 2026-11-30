"""Calculate monthly product revenue and reshape the results into a month-by-product table.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    sales = pd.DataFrame({'Month': ['Jan', 'Jan', 'Jan', 'Feb'], 'Product': ['P', 'P', 'B', 'P'], 'Units': [2, 3, 1, 4], 'Price': [15, 15, 60, 15]})
    sales['Revenue'] = sales['Units'] * sales['Price']
    print(sales.pivot_table(index='Month', columns='Product', values='Revenue', aggfunc='sum', fill_value=0))

# Verified sample output:
# Product   B   P
# Month
# Feb       0  60
# Jan      60  75
# Important functions:
# pivot_table(index=..., columns=..., values=..., aggfunc=...) summarizes and reshapes records.
