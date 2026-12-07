# Approach
### Data format

I decided to build a dictionary mapping every node to its neighbors. Since the puzzle says the links are bi-directional, I made sure to add the linkage both directions, even though the puzzle input doesn't list both.

In the end, I have a dictionary with a key for every node, and the value is a list of its neighbors.

I added the target offset and the final target node that we want as keys so that I can make unit testing much simpler.

#### Time Complexity

$\Theta(n)$ where $n$ is the number of lines in the file/size of the input.

### Part 1
> _What is the ID of the light which is exactly in the middle of the grid?_

My thinking here was pretty simple: you can find the center by finding the only point that is equidistant from all 4 corners.

Ok...so in order to use that, I had to first find which nodes were the 4 corners. Luckily, the puzzle said that every node is "fully connected" meaning the corners will be the only nodes with only 2 neighbors. Since my dictionary has a list of neighbors for each node, I was able to just find the nodes that have only 2 and there are my corners.

Next, I needed to figure out how to find the only point that was equidistant from all 4 corners. Enter the good old BFG...I mean BFS!

I wrote a very simple BFS that starts at one point and visits every single node in the tree, calculating the distance for each. I then run it for all 4 corners and do an intersection of the results. If I was correct in my thinking, there will only be 1 point that is common across all 4 corners with the same distance.

Sure enough, it worked great!

#### Time Complexity

The BFS that I wrote is really basic and so it is $\mathcal{O}(n^2)$. I run this for each of the corners of the grid...so that keeps the complexity there.

### Part 2
> _what are the coordinates of the light with ID 2026?_

Alright...this one was confusing to me for a while. Again, lack of sleep, I guess.

Long story short, it's asking you to flip and/or rotate your grid and then "shift" it so that the given points (`1`, `2`, `3`) are overlaid successfully on the given coordinates. Once you find the correct orientation, simply give the coordinates for the value of `2026`.

Ok, so the first thing I needed to figure out, was how to get my general/abstract tree into actually assigning coordinates to each point. This is what took me the longest...as the first thing I did was update my BFS to simply label them in a diagonal ordering because that's GENERALLY how the BFS visits them. I built it and it worked great on the sample...but whenever I tried it on the actual input, it couldn't find the correct orientation/overlay. Turns out with the larger set, the BFS doesn't follow diagonal ordering 100% of the time, which of course caused issues with my ordering. Ok, so back to the drawing board...

After hemming and hawing for a while, I figured I would try an approach of using the manhattan distance of every point from TWO different corners (the top two). So from those two corners, we get
two equations with two unknowns:

$r + c = d_{(0,0)}$

$r + (n-1-c) = d_{(0,n-1)}$

So we can then take those and add them together:

$d_{(0,0)} + d_{(0,n-1)} = 2r + (n-1)$, so $r = (d_{(0,0)} + d_{(0,n-1)} - (n-1)) / 2$

And subtract them:

$d_{(0,0)} - d_{(0,n-1)} = 2c - (n-1)$, so $c = (d_{(0,0)} - d_{(0, n-1)} + (n-1)) / 2$

That gives us the correct coordinates for every point in the grid!

Alright, the hard part is done. Now we need to check all 8 orientations possible by flipping and rotating a matrix. By simply starting at different corners and changing which "adjacent" corner we use in our calculation, we effectively create the 8 rotations.

Now we get the offset expected by subtracting point `1` coordinate from the shifted coordinate. With that offset found, we use it to shift points `2` and `3` and check if they match. If all 3 of those points line up and work, then we have the correct orientation!

Now that we have the correct orientation and each point labelled correctly with its coordinate, we just need to return the coordinate of `2026`.

Whew!

#### Time Complexity

I call the BFS multiple times here, but overall it stays as $\mathcal{O}(n^2)$.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.11 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        1.546 |                       0.650 |
| **Part One** |                         2.030 |                       0.923 |
| **Part Two** |                         8.896 |                       3.804 |
| **TOTAL**    |                     **12.472** |                   **5.377** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

Overall time is going to remain at $\mathcal{O}(n^2)$.

#### Possible Improvements

Honestly, I'm just happy I figured this one out...I haven't had time to think about any improvements yet.
