# Minor 1 walkthrough

## Question 1

1. Unpack each record into a name and three marks.
2. Pair the marks with the three cutoffs using `zip(marks, minimums)`. Check each mark using `>=`.
3. Use `all()` to require all three comparisons. Store the resulting label under the student's name.

Expected for the sample input: Asha passes with one mark exactly at the cutoff. Ravi fails because his first mark is 39. An ordinary loop that updates a dictionary works as an alternative to the comprehension. If you accept arbitrary data, validate the record length before calling `zip()` because it truncates to the shortest input.

## Question 2

1. Lowercase the text before counting.
2. Replace punctuation with spaces to avoid joining surrounding words. Split on whitespace.
3. Count tokens using `Counter(words)` and select up to five `(word, count)` pairs using `most_common(5)`.

Sample input `Python, python! is fun.` prints `python 2`, then `is 1` and `fun 1`. As an alternative, update a dictionary with `counts[word] = counts.get(word, 0) + 1` and sort pairs by descending count before slicing.

## Question 3

1. Define a local-part segment and a domain-label pattern. Repeated dot-separated components require a nonempty segment after each dot.
2. Require `@` and an ending of `.edu` or `.org`.
3. Apply `pattern.fullmatch(address)` to every address and add it to the corresponding list.

In the supplied example, `student@college.edu` and `team@lab.example.org` are valid. Missing `@`, consecutive dots, and a `.com` suffix fail. As an alternative, split once at `@`, validate the components with separate regular expressions, and use `endswith(('.edu', '.org'))` for the suffix.

## Question 4

1. Use `json.load(file)` and check that the parsed object is a list.
2. Compare each salary with the strict cutoff. Catch malformed JSON through `ValueError` and missing salary through `KeyError`.
3. Write the filtered list with `json.dump(rows, file, indent=2)`. The original input file remains the source.

With 70,000 as the cutoff, the output contains John Doe only. As an alternative, loop over the records, handle `KeyError` per record, and explicitly report the skipped records if the exam question permits partial output.
