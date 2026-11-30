# Minor 2 walkthrough

## Question 1

1. `np.arange(1, 101).reshape(10, 10)` creates the sample matrix.
2. On row `r`, slice from column `r` onward for the upper triangle and through column `r` for the lower. Leave all other locations zero.
3. Reverse rows with `a[::-1, :]`, columns with `a[:, ::-1]`, and both with `a[::-1, ::-1]`.

The original top-left entry is 1. The top-left entries of the three reversed matrices are 91, 10 and 100 respectively. `np.triu(a)` and `np.tril(a)` show a shorter alternative for checking the slicing answer.

## Question 2

1. Build `A` with one row per equation and put each right-hand-side value into `b`.
2. Use `np.linalg.det(A)` and `np.linalg.matrix_rank(A)` to check the matrix. Here the determinant is −1 and the rank is 3.
3. Solve with `np.linalg.solve(A, b)`. Use `np.allclose(A @ solution, b)` to verify it.

The solution is `x=2, y=3, z=-1`. The inverse alternative is `np.linalg.inv(A) @ b` when the matrix is non-singular. The direct solver avoids forming an inverse.

## Question 3

1. Build the DataFrame with the columns and rows in the question paper. Select `[['Empno', 'Salary']]` for the first display.
2. Use a Boolean mask `employees['Salary'] > 12000` with `loc`. The filter returns Nair and Patel.
3. Use `assign(Deptno=...)` to create a second DataFrame. Update all its rows with `loc[:, 'Deptno'] = 25`.

Using `copy()` followed by `result['Deptno'] = ...` is another way to create and update the second DataFrame. Check that all five resulting department values equal 25.
