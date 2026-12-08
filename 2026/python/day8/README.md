# Approach
### Data format

Just read each piece of information explicitly from the input and store it in a dictionary to use later.

#### Time Complexity

$\Theta(1)$ because it's just reading 3 lines every time.

### Part 1
> _what is the password?_

So for this part, I initially just built the string exactly as described in the problem. I ran a `while` loop that keeps appending the next chunk of characters until the length of my string was longer than the `offset + start`. Then I just returned the substring. It worked, and I was able to write it extremely quickly.

However, after part 2, I went back and just rewrote it to use my code from part 2...so see that below.

#### Time Complexity

My original was $\mathcal{O}(n)$, but look at my analysis for part 2 for the updated complexity.

### Part 2
> _What is the new password?_

Yeah, this is the classic AoC puzzle! Do something super simple for part 1 and then make it completely unrealistic for part 2 so you have to rethink your approach completely. For reference, using the same algorithm I originally had for part 1 would result in a string that is over $10^14$ characters long...probably not going work out so well for me.

Alright, so there's obviously a "trick" or a different way to think about this problem.

I immediately started thinking about how you should be able to map any character at any index back to the source seed using some mathematical model. So I started writing down indexes, creating tables, all sorts of stuff...

I just wasn't seeing it.

But I kept working around numbers, and I started seeing some things in all of my chicken scratch. Specifically, some of the notes I had were around the fact that each step you are making the entire string $\frac{n^2+n}{2}+5$ length. I then started thinking that you can figure out exactly which step gives you your final password. For the example, it was still in the millions of steps...so that didn't immediately help, but it was progress ( $10^14$ down to $10^6$ in one iteration...

Wait...what if we did it again? and again? It then hit me:

You can go character by character and find the source index from the previous step! Repeat that until you're in the original seed, and you can get the actual character!

Let me explain using the example:
* The password starts at index 59 (because 0-based).
* Using quadratic formula we can find that that specific index was added to the string in the 10th step. Ok...great...
* Now, we need to figure out what index put down the character that was copied over to this position in step 10.
* This part is pretty simple in that we know the index we're looking for (59), and we know it happened in the earlier step (step 10). So the number of characters that were added before then would be the seed size + total characters added before step 10. So how far before our current index is that? In this case: $59 - (5 + \frac{10*9}{2})=9$.
* What does that mean, exactly? It means it is the 9th index that gives us that specific character in our password!
* Now, the last small detail is that we're adding the **reversed** data, so to find the ACTUAL index, we have to basically count that 9 backwards from the end of what was added in that step. This ends up being $2n-2-x$ where $n$ is the step number, and $x$ is the number we just calculated in the previous step. So for this example: $2*10-2-9$ which equals...well...9 again.

It's important to notice at this point that we have not looked at the actual VALUE of anything yet...this is all based solely on indexes. So we continue this process backwards until we can get our index somewhere in the original seed.

* Is our new index (9) smaller than the length of our seed? No. So repeat the above with `9` as our current index
* Using quadratic formula, we find index 9 was added in the 3rd step
* The number of characters that were added before then is $9-(5+\frac{3*2}{2})=1$.
* Get the actual index by accounting for the reverse: $2*3-2-1=3$.
* Our index that fed index 9 (which in turn fed index 59) is index 3.

We now have index 3, which resides in our original seed! Specifically, `seed[3] == 'd'`

There's the first character of our password in this example. Repeat all of the above for the entire length of your password and then you have the result.

#### Time Complexity

Due to the shrinking nature of how fast we collapse the index, this runs incredibly fast. I'm not exactly sure, but I think it's somewhere near $\mathcal{O}(\log(\log(n))))$ where $n$ is the length of the expected string.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.009 |                       0.009 |
| **Part One** |                         0.012 |                       0.005 |
| **Part Two** |                         0.024 |                       0.007 |
| **TOTAL**    |                     **0.045** |                   **0.021** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

Crazy fast. See above for individual parts.

#### Possible Improvements

I have nothing. I think this is great. Running both parts in 21μs is super optimized.
