# Approach
### Data format

Just read the line as a string...that's all.

#### Time Complexity

Reading in a single line of text is $\Theta(n)$ where $n$ is the length of the line.

### Part 1
> _Starting at a red waypoint, what distance would the program cause the robot to travel?_

While I originally wrote this in a super verbose way by only using one instance of the string `roygbv` and walking through the input, getting the index of the next character, having an if-block that checks all cases and determines the distance, etc...I decided to make it more concise. The original way certainly worked, and it was fast (~600μs)...but I really like how tight and extensible this one is.

Basically, instead of 1 copy of `roygbv`, I make 2 copies back to back: `roygbvroygbv`. I then walk through the input and for each character check where the next instance of that character is in that string...which guarantees it will always find one AFTER my current index. This means my distance is ALWAYS just going to be the `(index of the character - my current index)`...which greatly simplifies the logic. I then move my current position to be the FIRST instance of that character, keeping the current index in the first half of my string.

#### Time Complexity

Since I have to walk through each character of the input, this is $\Theta(n)$ where $n$ is the length of the input.

### Part 2
> _Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?_

By nature, the furthest distance you have to travel is always going to be either to the next instance of your current character, or the one PREVIOUS in the original list of `roygbv`. This means we can use the exact same code we have in the first part as long as we re-sort the input into grouping all of the same letters together, followed by all of the letters directly before in the input. In otherwords, if we start at `r`, group all of them together, then move BACKWARDS to `v`, group them, move backwards to `b`, group them, etc...we end up with a new input string of `rrrr...vvvv...bbbb...gggg...yyyy...oooo...`, which when we apply the logic from part 1 to it, will give us the furthest distance possible.

So the only "hard" part here is creating that new input string. I just told it multiply each character in the above order by the number of times that character appears in the string and append them into one large new input string. Boom. Done.

#### Time Complexity

This time complexity is a little more nuanced, but in the end, it still comes out to $\Theta{O}(n)$ where $n$ is the length of the input.

This is because the way I am implementing it, specifically using x*d.count(x) to duplicate the strings, is actually the fastest way to do this in Python, because it uses the underlying C level code within Python. Since the length of COLORS never changes, it's constant time...therefore, the building of the string is $\Theta{O}(n)$, and then I have to do the same walk through each character of the input as in part 1, which is $\Theta(n)$...

Therefore, the total complexity would be $\Theta{O}(n)$.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.010 |                       0.010 |
| **Part One** |                         0.177 |                       0.007 |
| **Part Two** |                         0.163 |                       0.010 |
| **TOTAL**    |                     **0.350** |                   **0.027** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

All parts of this code are simply $\Theta(n)$ where $n$ is the length of the input string...so that means the whole thing is also $\Theta(n)$

#### Possible Improvements

Honestly, I'm not sure what more I could do here... My original, more verbose, code may have been SLIGHTLY faster, but I didn't like the actual code as much. So the fact that this can run so incredibly fast as it is, I'm happy keeping it just like this.
