# Practical syntax cheatsheet

| Task | Example |
| --- | --- |
| Parse and format | `score = int(input('Score: '))`, then `f'{score:03d}'` |
| Loop through records | `for index, (name, score) in enumerate(records, 1)` |
| Pass every subject | `all(mark >= 40 for mark in marks)` |
| Stable deduplication | `list(dict.fromkeys(values))` |
| Count words | `Counter(text.casefold().split()).most_common(5)` |
| Read a file | `with path.open(encoding='utf-8') as file` |
| Read CSV or JSON | `list(csv.DictReader(file))` or `json.load(file)` |
| Match whole input | `re.fullmatch(r'[A-Z]{2}[0-9]{3}', code)` |
| Capture positions | `[(m.group(), m.span()) for m in re.finditer(pattern, text)]` |
| Reverse matrix axes | `a[::-1, ::-1]` |
| Triangular slices | `upper[row, row:] = a[row, row:]` |
| Solve and verify | `x = np.linalg.solve(a, b)`, then `np.allclose(a @ x, b)` |
| Keep valid Pandas rows | `df.loc[(df['Salary'] > 12000) & df['Dept'].isin(['IT', 'HR'])]` |
| Add and update a column | `other = df.assign(Deptno=10)`, then `other.loc[:, 'Deptno'] = 25` |
| Fill and group | `df['Pay'].fillna(df.groupby('Dept')['Pay'].transform('median'))` |
| Audit a join | `left.merge(right, on='ID', how='outer', indicator=True)` |
| Tokenize | `RegexpTokenizer(r'[A-Za-z]+').tokenize(text.lower())` |
| Lemmatize verbs | `WordNetLemmatizer().lemmatize('went', pos='v')` |
| Count bigrams | `nltk.FreqDist(nltk.bigrams(words)).most_common(5)` |

Use parentheses around each Pandas comparison. NumPy `*` multiplies element by element and `@` multiplies matrices. For file input, keep source paths relative to the script through `Path(__file__).resolve()`.
