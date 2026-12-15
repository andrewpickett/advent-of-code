# Approach
### Data format

When I first wrote it, I got excited because I was able to use my custom `Grid`. I simply pulled the file into my `Grid`, told it to map all the points' neighbors, and just returned it.

After finishing part 1, I decided I didn't need all of the features of my `Grid`, and a standard 2d array was fine. So I just changed it to that.

The one unique thing that I did, which I often do with these types of problems, is I wrapped the entire 2d array in obstructions (`#`). This makes it easier for me to do neighbor comparisons, because I don't have to really worry about the border...they're just solid and impassable.

#### Time Complexity

Since it's just reading each row in the file and setting those as the rows in my array, it's $\Theta(n)$.

### Part 1
> _How many microseconds would it take to print a partially-repaired mainboard with as many traces as you can deduce?_

We just need to go through the input, checking for any squares that we can definitively determine the value, and then repeat until we make it through the whole input without making any changes.

The way we know if we can change the value is by looking at all of the neighbors and if there are only 2 possible ins/outs for the cell, then we can put the value.

* If two adjacent edges are "blocked" by either a `#` or another value that doesn't have a connection at that point, but the other two are not, then we can state which specific character it is.
* If two opposing edges are "blocked" for the same reasons, then we know it must be the appropriate `|` or `-`

So just keep iterating, doing those checks, setting the values, etc...until we make it through every node and don't make any changes.

Then we just run the calculation they mentioned.

#### Time Complexity

Absolute worst case would be $\mathcal{O}(n^2)$ since we iterate over every node (`n`) and might have to iterate over them all again for the deduction.

### Part 2
> _How many microseconds would it take to print?_

Ok...I'm not happy. I'm really not happy...

So, I felt really good doing this one. I had a plan: using my existing 2d array, I would just start at the top left, find all neighbors that are "valid" (basically any that "connect" to the current node, or are `.`), and essentially just do a depth-first search through until I find a path where the number of visited nodes is equal to the total number of nodes. Seemed super simple. So I wrote it REALLY fast, tested it against the sample data, and kicked it off on my input...

...

...

...30 minutes later, it was still running...and I fell asleep...

...

...

...an hour later I woke up, and it was still running...so I said "forget this" and went to bed.

I woke up...it was still running. I took a shower...it was still running...finally, right before heading to work, I had an answer. Thankfully it was the correct one!

Clearly I was not happy with this approach, but it got me my answer.

So I decided to try to figure out better algorithms. This basically comes down to determining a Hamiltonian Cycle...which happens to be an NP-complete problem. I tried so many things: I changed my DFS from iterative to recursive (and had to up my max recursive depth to over 10,000) and back to iterative. I tried saving the complete state at every step in the process and I tried keeping only one instance and updating it back and forth. Nothing seemed to make it complete in a decent time (basically I would let it try for about 10+ minutes and then killed it).

I added in some pruning and backtracking...but nothing worked. I got my sample solution down to ~10ms, though...I guess this is why exponential complexity is a "bad" thing.

Long story short: I'm not sure how I'm going to make this better. I'm sure there are some other prunings and heuristics that I could probably employ, but I honestly don't even know...I'll plan on coming back to this.

#### Time Complexity

AT LEAST $\mathcal{O}(n^2)$...which I've had worse, but nothing on a 140x140 grid...

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.390 |                       0.546 |
| **Part One** |                         34.215 |                       35.297 |
| **Part Two** |                         N/A |                       N/A |
| **TOTAL**    |                     **N/A** |                   **N/A** |

** My part 2 is so inefficient, it took a VERY VERY VERY long time to run...after it finished, I forgot to write down the time, and there was NO WAY I was about to run a perf test on it...maybe if I improve the algorithm, I'll fill this in...but for now, it's just N/A

#### Time Complexity

I don't want to talk about this.

#### Possible Improvements

See my comments on part 2 above...I don't want to talk about it.
