# Approach
### Data format

Hurray for my `Grid` class! All I'm doing here is creating a list of `Grid`s representing each of the regions in the input.

#### Time Complexity

$\Theta(n)$ for reading each line of the file.

### Part 1
> _What do you get if you multiply these values together?_

Looking at the actual input values, each robot is in its own isolated partition of the region...which I guess maybe the puzzle's text implies, but doesn't explicitly state. So that makes our lives MUCH easier for this because we don't have to worry about two robots ever bumping into each other. Each region has exactly 1 robot and 1 safe space...Plus the robot is always starts in the top left of its partition and ends in the lower right of its partition.

So originally I had code to run the shortest path from every robot to every end to find all of the possible configurations with their distances, to which I would then determine which combination gave the shortest total values...but because of the above condition, we only need to run our path algorithm once per robot.

So, luckily, I had written an A* path traversal algorithm that works with my grids. All I have to do is run that traversal algorithm for each start to end point, get the length of the resulting path for each robot, add them all up for each region, and then return the product.

Really very simple thanks to my past-self. Thanks Past-Self!!

#### Time Complexity

Since I'm just using A* without any heuristic function, my A* is actually just Dijkstra's algorithm. Since I'm not doing any super optimized data structure or anything, I believe that means my complexity would be $\mathcal{O}(n^2)$

### Part 2
> _What do you get if you multiply these values together?_

Well damn...this is not going to be fun.

#### Time Complexity

TODO

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.11 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        0.042 |                       0.068 |
| **Part One** |                         26.387 |                       6.380 |
| **Part Two** |                         TODO |                       TODO |
| **TOTAL**    |                     **TODO** |                   **TODO** |

** *Ran each part 1,000 times and averaged the run times to get final execution time*

#### Time Complexity

TODO

#### Possible Improvements

TODO
