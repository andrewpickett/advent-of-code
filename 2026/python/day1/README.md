# Approach
### Data format

I wanted to convert the list of numbers to a dictionary where the values are simply the count of the number of occurrences of the key in the list. For example:

```json
[1, 2, 3, 2, 2, 2, 5]
// Convert to
{1: 1, 2: 4, 3: 1, 5: 1}
```

Fortunately, python has a collection that does exactly that: `Counter`

So all I had to do was read in each of the lines as integers and then pass that list to the `Counter` constructor and sure enough, I have exactly what I want.

#### Time Complexity

Reading each line of the file is $\mathcal{O}(n)$ time, and then initializing the `Counter` object is another $\mathcal{O}(n)$. Therefore, the overall time complexity would be $\mathcal{O}(n)$.

### Part 1
> _What do you get if you multiply together the three IDs which appear most often?_

This is really trivial now that I have the data in the format that I want. using the `heapq` package, I can use the builtin function `nlargest` to return me the `n` keys of the largest values in my map...which is exactly what is being asked. So I just do that and multiply them all together.

#### Time Complexity

`heapq.nlargest` has a time complexity of $\mathcal{O}(n \log k)$...so for this problem, since $k$ is always $3$, it ends up being $\mathcal{O}(n)$.

### Part 2
> _What do you get if you multiply together the three IDs which appear least often?_

...exactly the same as part 1, except use `nsmallest`. That's...really it...

#### Time Complexity

`heapq.nsmallest` also has a time complexity of $\mathcal{O}(n \log k)$...so for this problem it's also $\mathcal{O}(n)$.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.492 |                       0.309 |
| **Part One** |                         0.045 |                       0.011 |
| **Part Two** |                         0.046 |                       0.007 |
| **TOTAL**    |                     **0.583** |                   **0.327** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

Total time complexity for this puzzle would be $\mathcal{O}(n)$

#### Possible Improvements

Theoretically, I could probably just iterate over the entire input, keeping a count of maximum and minimum values that I encounter AS I go. This would bring the time down a little bit, but that would be really ugly code compared to what I have. Plus the fact that it already runs the full puzzle input in 327 μs...so...not much need to optimize.
