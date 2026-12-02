# Approach
### Data format

In order to speed up my algorithm, I decided to put a little bit more work in the data formatting which removes complexity in each
of the other parts of the problem. Basically, I iterate over each instruction in the file and create a simple object that
stores the instruction type, start coordinate, and end coordinate and saves those objects in a list:

```python
[
  {
    "i": "on",
    "s": (100, 200),
    "e": (900, 950)
  },
  ...
}
```

#### Time Complexity

This is $\Theta(n)$ where $n$ is the number of instructions in the file. I could probably optimize this a little bit by removing
a bunch of the duplicated operations (like `.split()` or `.strip()`), but I was able to get the entire data structure created
with a single list comprehension...which is awesome.

### Part 1
> _After following the instructions, how many lights are lit?_

**UPDATE:** I decided to go back and optimize this quite a bit more by doing everything with a 1-d array instead of a 2-d array.
I initialize a 1,000,000 element array of `0`s and then iterate over each instruction and use Python slices to replace whole sections of the array.
This drastically helped the speed and complexity of the code, bringing the run time down by multiple orders of magnitude! I'm leaving
my original writeup here because it gives insight into the steps I took to solve this.

---

Ah, the first puzzle where creating the data structure and parsing the input is the most difficult part. I decided to just
implement this one exactly as described: create a 1000x1000 2-d array initialized to `0` and then run through all of the
instructions one by one changing the values in the grid.

Once the grid is initialized, we parse the input lines. The first step is to determine the coordinate range that will be
impacted, which I do through just a bunch of split/parse commands.

Once I have the coordinates, I check the command -- if it's "turn off" just iterate over those coordinates from start to end
and set the value to 0. If it's "turn on" set it to 1. If it's "toggle" just switch it.

It's not efficient in any capacity -- I imagine the "better" way to do this is to just keep a state or counter instead of
actually manipulating a 2-d array, but it finishes in about 5 seconds as is, which is fine with me.

#### Time Complexity

My new code for this runs in $\mathcal{O}(ng^2)$ where $n$ is the number of instructions in the file, and $g$ is the number of rows in the grid. For a given grid size, it becomes a simple $\Theta(n)$, but since this grid is $1000 * 1000$ elements, it definitely adds quite a bit of overhead, and so I'm including it in the analysis.

### Part 2
> _What is the total brightness of all lights combined after following Santa's instructions?_

Exactly the same as part 1, but change the behavior based on the command. So instead of only having 0/1 values, we simply
use the command to determine how much to change the value (1, -1, or 2). By just updating that function that checks the commands,
the code worked as is. It's still super slow, but it works.

#### Time Complexity

Same code, same complexity: $\mathcal{O}(ng^2)$

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.407 |                       0.197 |
| **Part One** |                         164.882 |                       47.506 |
| **Part Two** |                         412.722 |                       78.980 |
| **TOTAL**    |                     **578.011** |                   **126.683** |

** *Ran each part 1000 times and averaged the run times to get final execution time*

#### Time Complexity

As stated above: $\mathcal{O}(ng^2)$ where $n$ is the number of instructions and $g$ is the size of the grid.

#### Possible Improvements

Seeing as I already improved this code from taking about 2-5 seconds to run each part to taking 150ms, I'm pretty happy with the improvements I made. Changing from doing a lot of instruction operations one by one to using slices to replace entire sections as well as changing from using a 2-d array to a 1-d array really improved a lot. I'm sure there's still some more tricky things that can be done, but I'm quite happy with this now.
