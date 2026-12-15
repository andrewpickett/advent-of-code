# Approach
### Data format

Just read each line of the file as a list. Nothing special.

#### Time Complexity

$\Theta(n)$ for the $n$ lines in the file.

### Part 1
> _What location ID does the logistics software report for item number 2026?_

Really, I just wrote really crude/ugly code that implemented each and every instruction type and then ran each line through it. It worked just fine, but it was ugly.

I came back afterwards and realize how much simpler the code could be. Basically, if the equation doesn't have a conditional, you just ALWAYS add or subtract...and if it DOES have a conditional, you add or subtract only if that conditional is true. Right. That's obvious. But, because of that, we can just say "if length is 5 OR the conditional is met, then perform the operation. Otherwise, don't do anything."

It's a small clarification, but by doing that, it made the actual operation code very simple. Next I just looped over all instructions, and ran that one small function on the input, updating the value as I went...

Well, that's exactly what `reduce` does in Python: it applies a function for every element in a list, updating the resulting value as it goes until it runs all of them. So I was able to rewrite my entire part 1 in just a couple lines of Python code.

Pretty slick!

#### Time Complexity

$\Theta(n)$ for each of the $n$ lines of the file.

### Part 2
> _How many location IDs produce item number 2026?_

This one was kind of maddening, because I could see exactly how to do it in my head, but could NOT put it in code. Since we were trying to find the STARTING point, I figured I would just start with `2026` and walk backwards through the instructions until I had a list of all the numbers that worked to get us there. Each instruction was basically the inverse of the original at that point. So using the example, if we start at 2026 and look at the last instruction:
```
acc = acc + -359
```
We replace the left hand side with our target and get `2026 = acc + -359`. We just think "what values work in this equation?" In this situation, there is only 1: `2385`

Great, so move to the next equation and plug that value in to the left hand side: `2385 = 4769 - acc if acc < 2385`.

Ok, so here's where we start to get interesting. If we solve for `acc`, we find that `acc = 2384`. Great! But that's not all!
Since `2384` is less than `2385` that equation works and that value is valid...but if `acc >= 2385`, then we don't even DO that equation at all. This means that in that situation, in order to end up with `2385`, we could enter this instruction with the value of `2385`, since that would mean don't do anything and make it to the next instruction...

So after these 2 instructions we have two possible values that we need to check: `2384`, `2385`

I started continuing that logic up by hand, and realized I was definitely going to make a mistake somewhere pretty quickly, but it didn't SEEM like it would be that many values. So I quickly wrote up the code that I thought and it just hung there. I knew it couldn't be this simple...I stopped the run and started debugging it, and realized very quickly how many possible values there were going to be...

Alright, so I knew this was the "right" approach, but I could very clearly see that listing each one of them out wasn't going to be feasible...so I decided to try the next logical thing: just keep track of the NUMBER of possible values -- we don't need the exact values...just the final number of them. So looking at the inputs again, both of these instructions kept the possible number exactly the same:
```
acc = acc + x
acc = y - acc
```

The only time the number of possible inputs would increase (or decrease) is in the case of the conditionals. So I started looking at them closer and kept trying different things like:

_If our equation is `acc = acc + x if acc < y` then maybe we increase the number of possible values by `x-y`_

or other variations of that and I wrote up tables to show my logic and it SEEMED to be going somewhere...but after 20 minutes of trying, I realized this was all very...well...conditional...and that wasn't going to work in the general sense.

Back to the drawing board.

Alright, so I know listing every single value doesn't work...I know just tracking the number of values doesn't work...so what's the NEXT iteration?

RANGES

This was it. I decided that I could keep track of the RANGES of valid numbers, since it seemed like each step would add possible values in semi-continuous ranges -- some of which were very large. This is why the number of possible values ballooned up so quickly.

So I decided to instead write the code to determine for a given step, go through each of the ranges of values I already have and run the operation like I had listed initially to calculate a new range (or ranges) of values that would work. Once I have all of the possible ranges for each of the original possible values, I collapse the ranges back together to reduce duplicates and overlap.

I let that run and in the end I just have an array of ranges. To get the total number of possible values, you just have to add up all of the ranges and return the result.

Yeah...120+ TRILLION possible values was not something I was going to be solving by hand or listing every single one out...

#### Time Complexity

Well, this is probably a little difficult to calculate. In theory, the worst possible case would be that every instruction is a conditional one -- which creates at least 1 additional range per step. This means that in that case, the number of ranges would double every step, and I iterate over all of those for each instruction...which would mean it's $\mathcal{O}(2^n * n)$. However, many of the instructions don't double the count of ranges, and after each pass I collapse the ranges back down which eliminates a number of them. So in practice, I think this is closer to $\mathcal{O}(n \log r)$ where $n$ is the number of instructions and $r$ is the largest number of disjoint ranges I ever have at a given time.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.042 |                       0.049 |
| **Part One** |                         0.062 |                       0.034 |
| **Part Two** |                         276.815 |                       166.848 |
| **TOTAL**    |                     **276.919** |                   **166.931** |

** *Ran each part 1,000 times and averaged the run times to get final execution time*

#### Time Complexity

See my analysis of part 2, as it would be the bottlneck here.

#### Possible Improvements

I can't think of any right now. This is pretty slick, if I do say so myself.
