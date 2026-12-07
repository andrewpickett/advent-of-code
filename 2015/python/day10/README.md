# Approach
### Data format

Just read the input as a single string. Nothing fancy.

#### Time Complexity

$\Theta(n)$ where $n$ is the length of the single input string.

### Part 1
> _Starting with the digits in your puzzle input, apply this process 40 times. What is the length of the result?_

I'm sure there's a better way to do this, but I just did exactly what the directions say. I just kept building strings
based on the rules/numbers. It finished just fine...so I'm good with it.

#### Time Complexity

$\Theta(mn)$ where $m$ is the number of iterations to run and $n$ is the length of the input string.

### Part 2
> _Now, starting again with the digits in your puzzle input, apply this process 50 times. What is the length of the new result?_

I was lazy -- I just ran the exact same code but with 50 iterations instead. It worked as it finished in <20 seconds.
I don't feel like trying to figure out the optimization here...

#### Time Complexity

$\Theta(mn)$ where $m$ is the number of iterations to run and $n$ is the length of the input string.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.018 |                       0.050 |
| **Part One** |                         274.307 |                       7223.606 |
| **Part Two** |                         9315.757 |                        |
| **TOTAL**    |                     **9590.082** |                   **** |

** *Ran each part 20 times and averaged the run times to get final execution time*

#### Time Complexity

TODO

#### Possible Improvements

TODO
