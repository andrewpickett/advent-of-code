# Approach
### Data format

I kept going back and forth how to implement this, so as such, my data format kept changing. However, after many iterations, I ended up
only needing to read the button presses from the input file and store them as a list.

#### Time Complexity

$\Theta(n)$ where $n$ is the number of button presses in the file.

### Part 1
> _what is the sum of every number reachable in at most three button presses?_

My first thought when doing this was to create a recursive function to basically do a BFS through all of the button
presses and just keep track of any numbers that I am able to build. It was late, and I was SOOO tired, so after about 10
minutes of staring at the screen, I realized the input space is small enough that I could just create one giant list
of every possible set of 3 or fewer button presses and then just run all of them and see what numbers I get...

So that's what I did!

Once I have my set of numbers that it was able to create by running every possible combination of button presses, I just
returned the sum. It runs in about 1ms, so I was pretty happy with it.

#### Time Complexity

Because I'm creating a list of every possible combination of each length up to 3, it would be $\mathcal{O}(n) + \mathcal{O}(n^2) + \mathcal{O}(n^3)$, where $n$ is the number of distinct buttons.
The general formula would be $\mathcal{O}(n^r)$ where $n$ is the number of buttons, and $r$ is the length of the sequence. This of course just simplifies to
$\mathcal{O}(n^3)$ in our case, which isn't great, but since $n$ isn't too many buttons, it's not too bad.

### Part 2
> _What is the sum of every number reachable in any number of button presses?_

Well...turns out I ended up creating a BFS after all. I decided to just do this BFS and put a limit on the values (`10,000`) since the puzzle says we can't go above that, so that it doesn't go on forever. It's a pretty straightforward implementation where I just add button presses to a queue and continually pop them off and run the operation. I keep track of every number that I encounter and put in my stop cases. Once I ran it, it finished really quickly and so then I just add up all the numbers it encountered. Now, I could probably go back and update part 1 to use this, but oh well...

#### Time Complexity

The BFS itself is $\mathcal{O}(mnt)$ time where $m$ is the upperbound limit, $n$ is the number of distinct buttons, and $t$ is the time it takes to actually execute a button press. Since my button press is also constant time, the entire time complexity of this
algorithm would be $\mathcal{O}(1)!$

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.11 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.009 |                       0.010 |
| **Part One** |                         2.531 |                       0.766 |
| **Part Two** |                         95.298 |                       26.469 |
| **TOTAL**    |                     **97.838** |                   **27.245** |

** *Ran each part 10,000 times and averaged the run times to get final execution time*

#### Time Complexity

Unfortunately, my part 1 is the slow one at $\mathcal{O}(n^3)$...so despite my part 2 being constant time, I have to put this one down as a total complexity of $\mathcal{O}(n^3)$.

#### Possible Improvements

Update part 1 to use the BFS, which would bring the total complexity down to constant time...but I'm tired, and don't want to right now.
