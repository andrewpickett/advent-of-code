# Approach
### Data format

When I first wrote it, I got excited because I was able to use my custom `Grid`. I simply pulled the file into my `Grid`, told it to map all the points' neighbors, and just returned it.

After finishing part 1, I decided I didn't need all of the features of my `Grid`, and a standard 2d array was fine. So I just changed it to that.

The one unique thing that I did, which I often do with these types of problems, is I wrapped the entire 2d array in obstructions (`#`). This makes it easier for me to do neighbor comparisons, because I don't have to really worry about the border...they're just solid and impassable.

#### Time Complexity

Since it's just reading each row in the file and setting those as the rows in my array, it's $\Theta(n)$.

### Part 1
> _How many microseconds would it take to print a partially-repaired mainboard with as many traces as you can deduce?_

TODO

#### Time Complexity

TODO

### Part 2
> _How many microseconds would it take to print?_

TODO

#### Time Complexity

TODO

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.11 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        TODO |                       TODO |
| **Part One** |                         TODO |                       TODO |
| **Part Two** |                         TODO |                       TODO |
| **TOTAL**    |                     **TODO** |                   **TODO** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

TODO

#### Possible Improvements

TODO
