# Approach
### Data format

I decided to just read the input as one giant string, since I'll just traverse over each character.

#### Time Complexity

Reading a line from a file takes $\Theta(n)$ where $n$ is the length of the line.

### Part 1
> _How many houses receive at least one present?_

This is really the first puzzle where we need to start "traversing" around a grid. So the first thing I wanted to figure
out was how to represent the position and how to easily represent directional navigation.

The grid was easy enough for this puzzle, since we don't need to worry about any neighbors or anything like that, we can
just keep track of our current position using a tuple of `(x, y)` coordinates.

For the directional navigation, I decided to just create a map of movements. Each character maps to a change in position
after being applied. So for example, `v` means "go down" so the _movement_ is a change of `-1` in the y direction and `0`
in the x direction. This means it can be represented with a change tuple of `(0, -1)`.

Once those were in place, it was just a matter of iterate over all characters in the input and apply their movements to them,
keeping track of the current position. Whenever you move, add that new position to a `set()`, and in the end, you have
the total number of positions visited.

#### Time Complexity

We have to run through every character in the input and perform some action on it -- this means it's $\Theta(n)$ where $n$ is the length of the input.

### Part 2
> _This year, how many houses receive at least one present?_

Part two actually isn't much different than part 1. The only difference is that we have to keep track of 2 different "current
positions" and alternate the movements between the two. So really, just make it in array of position tuples and a tracker for
which mover is being used is all that's needed to make this one work.

#### Time Complexity

We again have to run through every character in the input and perform some action on it -- this means it's also $\Theta(n)$ where $n$ is the length of the input.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.020 |                       0.026 |
| **Part One** |                         1.242 |                       0.642 |
| **Part Two** |                         1.341 |                       0.667 |
| **TOTAL**    |                     **2.603** |                   **1.335** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

Total time complexity is just $\Theta(n)$ for this whole puzzle where $n$ is the length of the input string.

#### Possible Improvements

I'm pretty happy with this. I'd love to get the total time for it below 1 ms, but it's not pressing. I'll have to think about any possible improvements.
