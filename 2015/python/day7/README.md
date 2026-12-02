# Approach
### Data format

I read in each line of the input as an individual string with any whitespace removed. All stored in a single list.

I would probably ideally make this more object oriented and parse each line into some sort of "Instruction" object that
can simply be run/evaluated -- but what I have works, so I don't see a need to change it. I just parse each line
as I process through it.

As an optimization, I changed it to return the data in a dictionary with an additional value to hold the return value from
part one. This is so that when I run part 2, I don't have to call part 1 again just to get the output...instead, I already have it,
which then isolates my part 2.

#### Time Complexity

$\mathcal{O}(n)$ to read each instruction from the file.

### Part 1
> _In little Bobby's kit's instructions booklet (provided as your puzzle input), what signal is ultimately provided to wire a?_

This one was fun. I like these kinds of puzzles, where we are basically building an assembly language interpreter.

I didn't do anything fancy or tricky here. I really just created a dictionary to hold each of the "registers" and then
implementations for each of the different instructions. Once I run through all of the commands, just take the value at
the key of `a` in the registers and return it.

One optimization that I did after the fact was changing my list of instructions to a `set()`. This changes my lookup of
`if x not in complete_ins:` from a $\mathcal{O}(n)$ lookup to a simple $\mathcal{O}(1)$ check.

#### Time Complexity

This algorithm should be $\mathcal{O}(n^2)$ because I'm looping over all of the instructions each time until I'm sure I've hit every instruction. It's not great, and I'm sure I could do better, but it's still really fast.

### Part 2
> _What new signal is ultimately provided to wire a?_

Ok...so just run part one's code again, take that value and set it on `b` to start, and run it again...is that really it??

...yes...yes it was...

#### Time Complexity

Same as above, since it's the same code: $\mathcal{O}(n^2)$ where $n$ is the number of instructions

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.055 |                       0.065 |
| **Part One** |                         7.520 |                       4.272 |
| **Part Two** |                         7.655 |                       3.861 |
| **TOTAL**    |                     **15.230** |                   **8.198** |

** *Ran each part 1000 times and averaged the run times to get final execution time*

#### Time Complexity

$\mathcal{O}(n^2)$ where $n$ is the number of instructions

#### Possible Improvements

I could probably do some memoization using `lrucache` to get this down to linear time...but I don't really feel like doing that right now, and it
is already quite fast.
