# Approach
### Data format

I read in each line of the input as an individual string with any whitespace removed. All stored in a single list.

#### Time Complexity

Time for this is simply $\Theta(n)$ where $n$ is the number of lines in the file.

### Part 1
> _How many strings are nice?_

It's really very straightforward to solve this one, because all you have to do is for each string in the input, run it
through a few regular expressions or basic rule checks to ensure it passes all of them. None of the rules are very difficult,
as they can be represented like this in pseudocode:

For a given string s:
* `if s.count("[aeiou]") >= 3`
* `if s[x] == s[x+1]` for some index `x` in the string
* if any of `['ab', 'cd', 'pq', 'xy']` are anywhere in the string

As long as all three of those are true, then it's a valid string. I originally had those all as separate checks and multiple
lines of code, but I was able to represent all of them as one long list comprehension, which was pretty slick!

#### Time Complexity

Well, I obviously have to loop over every row in the file, which is $n$ rows. The logic that I'm doing does some checks on up to at most the number of characters in each string, which is $m$ characters. However, since I have some short-circuiting with the `and` clauses, it means that would be absolute WORST case scenario, and that it likely would be under that. Therefore, this would be $\mathcal{O}(mn)$.

### Part 2
> _How many strings are nice under these new rules?_

This part is similar to the previous, but we just had to change what the rules meant. So instead of `s[x] == s[x+1]` for
repeated letters, we have `s[x] == s[x+2]` for repeated letters one place away. We can represent the other one by iterating
over every letter in the string and getting a count of each pair of letters `s[x:x+2]`...and if it's more than one, then
it passes as well. Again, it took a little playing around, but I got it all into one comprehension!

#### Time Complexity

We're doing the exact same thing basically as part 1 -- which means the time complexity would again be $\mathcal{O}(mn)$ where $n$ is the number of lines in the file and $m$ is the number of characters in each line.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.098 |                       0.148 |
| **Part One** |                         1.007 |                       0.560 |
| **Part Two** |                         1.877 |                       0.738 |
| **TOTAL**    |                     **2.982** |                   **1.446** |

** *Ran each part 20000 times and averaged the run times to get final execution time*

#### Time Complexity

Total time complexity for this entire puzzle is going to be the worst case scenario for any part, which means it ends up being $\mathcal{O}(mn)$ where $n$ is the number of lines in the file and $m$ is the number of characters in each line.

#### Possible Improvements

I already made the improvements that I could think of.
