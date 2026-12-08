# Approach
### Data format

Read in all of the lines of the input file to a list...pretty standard start.

#### Time Complexity

$\Theta(n)$ where $n$ is the number of lines in the file.

### Part 1
> _What is the total number of required instructions?_

Wow...ok...this was extremely difficult to comprehend on my first reading. This is where the lack of sleep and late nights really show the impact on me. My first thought through this was to take every permutation of every length of string of the colors and test them one at a time against each instruction and see if it matches.

So basically, do something like:

```text
for each line of the file:
    for each length of string from 1 to the length of the line:
        Get all possible strings of that length starting with 1
        Test that string repeated and see if it works on the instruction
```

I built it this way first, and it gave me the correct answer for part 1, but it took over 10 seconds...because obviously it is not at all optimal.

I immediately knew I need to tweak my approach. I didn't need to change much, actually. When I thought about it a bit more, I realized I just needed to change the algorithm to something more like:

```text
for each line of the file:
    for each length of string from 1 to the length of the line:
        Build a mask in place WHILE READING the instruction
        Test the remaining part of the string against the mask as it is built
```

It was a small change, but it completely changes the solution. It means I actually don't CARE what possible values there are, let alone the combinations of those values! It took a little bit of time to figure out the best way to actually implement the above, but in the end this new algorithm ran extremely fast.

#### Time Complexity

Iterating over every instruction in the input file: $\Theta(n)$

For each individual instruction: $\mathcal{O}(m)$ where $m$ is the length of the instruction

So total complexity would be $\mathcal{O}(mn)$

### Part 2
> _What is the fewest number of instructions required to reprint the single giant barcode?_

Well...I decided to just try concatenating every instruction together and letting it rip through my algorithm.

It worked beautifully. It finished in a few hundred milliseconds with the correct answer.

#### Time Complexity

Exactly the same as part 1, since it's the same algorithm...It ran quickly even though it was a massively large input string because it is still linear time: $\mathcal{O}(mn)$

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.867 |                       1.091 |
| **Part One** |                         6.213 |                       1.595 |
| **Part Two** |                         84.181 |                       16.359 |
| **TOTAL**    |                     **91.261** |                   **19.045** |

** *Ran each part 1,000 times and averaged the run times to get final execution time*

#### Time Complexity

$\mathcal{O}(mn)$

#### Possible Improvements

I already did quite a few, as mentioned in part 1 above...so I'm pretty happy with it right now.
