# Approach
### Data format

I decided to just read the input as one giant string, since I'll just traverse over each character.

#### Time Complexity

Reading a line from a file takes $\Theta(n)$ where $n$ is the length of the line.

### Part 1
> _...find MD5 hashes which, in hexadecimal, start with at least five zeroes._

I didn't really want to spend much time trying to optimize this one...at least not at first, so
I just went with a brute-force method to see if it would work. Basically just start at 1, and loop
through generating hashes with increasing values and check if the resulting hash starts with
5 zeroes. It took less than a second, so I figured it's good enough.

#### Time Complexity

Reading a line from a file takes $\Theta(n)$ where $n$ is the length of the line.

### Part 2
> _Now find one that starts with six zeroes._

I literally just changed the check from a `5` to a `6` on number of zeroes, and ran it. it took about
5 seconds, which is WAY too long normally, but honestly...I don't care. It gives the right answer
and I'm moving on.

#### Time Complexity

Reading a line from a file takes $\Theta(n)$ where $n$ is the length of the line.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.006 |                       0.001 |
| **Part One** |                         127.807 |                       175.685 |
| **Part Two** |                         4518.802 |                       6033.769 |
| **TOTAL**    |                     **4646.615** |                   **6209.455** |

** *Ran each part 100 times and averaged the run times to get final execution time*

#### Time Complexity

Total time complexity is just $\Theta(n)$ for this whole puzzle where $n$ is the length of the input string.

#### Possible Improvements

I'm not really sure how I would optimize this. I mean...the whole point of hashes is that they're not necessarily predictable. Which means we can't constrain our range or anything...and we actually need to run the has in order to see the output. There's probably some library or cool thing that I'm not thinking of..

I don't like this one. I don't like slow code...
