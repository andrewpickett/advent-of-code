# Approach
### Data format

I read in the data as a list of tuples, where each tuple is a single line from the input file. Example end result of
input is
```python
[
  (1, 2, 3),
  (4, 5, 6),
  ...
]
```
This allows me to just manipulate numbers easily as I go through the puzzle.

#### Time Complexity

Reading the input is $\Theta(n)$ where $n$ is the number of lines in the file. The comprehension of parsing each line into tuples is constant time because it's always the same size (`3`). Therefore, this part is $\Theta(n)$.

### Part 1
> _All numbers in the elves' list are in feet. How many total square feet of wrapping paper should they order?_

Another very simple puzzle. The hardest part of this is just parsing the input into a format that's easily usable. I decided
to just split on each line's `x` character and map them into integers so I can do arithmetic easily. Once that is done,
it's just follow the directions exactly to add together all the combinations of the 3 numbers plus the minimum of those.

#### Time Complexity

Just iterating over every element in the input list and doing some multiplication on them...that means this part is also $\Theta(n)$ where $n$ is the number of lines in the input.

### Part 2
> _How many total feet of ribbon should they order?_

Again, since we have the numbers already usable, it's just follow the math that is outlined. Nothing tricky here.

#### Time Complexity

Exactly the same as part 1: $\Theta(n)$ where $n$ is the number of lines in the input.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.288 |                       0.187 |
| **Part One** |                         0.238 |                       0.031 |
| **Part Two** |                         0.156 |                       0.026 |
| **TOTAL**    |                     **0.682** |                   **0.244** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

Since each part is $\Theta(n)$, then the whole complexity is $\Theta(n)$

#### Possible Improvements

Not really sure what I could do to improve this one. I'm pretty happy with how it looks and runs.
