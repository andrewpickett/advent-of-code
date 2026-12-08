# Approach
### Data format

Getting a `Grid` problem nice and early this year! So, because I already have my own `Grid` implementation that can read a file into a 2-d array of `Points` (containing coordinates and values), I decided to just use that for this problem.
Now, once I initialize the `Grid`, I realized I don't need EVERY point, just the ones that have trees. So I decided to only save the points that contain a `#` as the value. Then, in order to optimize, I went back and completely removed the value and just saved the points as a tuple so that I could try to make it a little faster. So in the end, I end up having a list of tuples which represent the `(col, row)` of every point that has a tree. For example:

`[(0,0), (0, 4), (4, 0), (4, 4)]`

I then also added the height of the grid as another piece of information extracted in order to help optimize a little bit more in the second step.

#### Time Complexity

Initializing the `Grid` is $\Theta(mn)$ where $m$ and $n$ are the dimensions of our input grid, because it does iterate over every element in the 2-d array in order to initialize points for the `Grid`. In practice, though, this can be simplified to $\Theta(n^2)$ where $n$ can simply mean 'the size of the grid'.

### Part 1
> _How many squares does the map contain?_

This part of the puzzle was pretty simple when you think about what needs done:
1. Iterating over all of the points, starting from the top left and going across each row one at a time
2. When you reach a tree, you assume it is the top left corner or any squares.
   1. This is because you have already checked any points above it and left of it and found any other squares it was part of where it isn't the top left
3. Check the rest of the row for any trees after the one you're looking at
4. If you find a tree in the same row, explicitly check if there are any trees at the other two points that would make it a perfect square
   1. So take the distance between the two trees in the same row, and then check if there are trees in the same columns at the row that is the same distance away
5. Repeat this for every tree in the row
6. Then once you're done with that first tree, move along and repeat for all trees in your list.

Example:
```text
#...#
.....
..#.#
.....
#.#.#
```

1. We have these 7 points to iterate over, in order: `(0,0), (0,4), (2,2), (2,4), (4,0), (4,2), (4,4)`
2. The first tree we see is `(0,0)` and we'll assume it's the top left corner.
3. Check the rest of the `0`-row
4. We find a tree at `(0,4)`, so the distance between the two is 4. Now explicitly check if `(0+4, 0+4)` and `(0, 0+4)` are in our list. In this case, those are both in our list, and so we know this tree we're looking at is the top left corner of a square!
5. There are no more trees in that row, so for that first point, it is the top left corner of EXACTLY ONE square.

When we check the point at `(0,4)`, it ends up not finding a square, because there are no more trees in the same row after it...but it has already been counted as part of that first square. So that's exactly what we want!

#### Time Complexity

Now, we can definitely add some small optimizations, where we only check points that can physically fit in the grid, but overall, we still are checking every TREE, not every POINT. This means our time is $\Theta(t)$ where $t$ is the number of trees in the input. Now, that means worst case scenario, every point in the grid is a tree. This would then make the performance $\mathcal{O}(n^2)$ with $n$ being the size of the grid, just like we referenced in the section above.

### Part 2
> _Allowing for rotated squares, how many squares does the map contain?_

Oof! Already rotating grids? It's only day 3!

*Slowly starts experiencing PTSD from the sea dragon problem from years ago...*

Luckily, when you stop and think about this, it's not really any different than part 1...you just have to switch up how you check for the other points. In short: we're going to assume any tree we find, when checking them all in order, is part of the upper left corner of a square.

The only difference now, is instead of just checking the rest of the **row** that we're one, we have to check the square of points to the right and below to find the next point.

For example, when we encounter the tree (`#`) below, we have to check all of the points marked with `X` for any trees.
```text
......
.#XXXX
..XXXX
..XXXX
..XXXX
..XXXX
```

If we find any trees in those `X` points, then we do the same basic idea as part one by explicitly checking the remaining two points, knowing the point we just found MUST be the top right point by just adding/subtracting the same distances to make a square. So just do this for every point like we did in part 1.

#### Time Complexity

Now, since we aren't actually checking every point in the grid, we're only checking points that we know are TREES, we're not actually checking every space in the area marked `X`...just the subset that contains trees. This means in practice, the time complexity would be $\Theta(t^2)$ where $t$ is the number of trees. Unfortunately, we again have to assume that worst case scenario every point is a tree. This is where the complexity is...well...not good. It ends up being $\mathcal{O}(n^4)$...which is horrendous! This is because we're already iterating over every tree (which could be $n^2$), and then for each tree found, we have to check every point to the right and below it...which is another $n^2$ points! So in worst case scenario, our complexity is $\Theta(t^2)$ `==` $\mathcal{O}(n^4)$

So...yeah...this is NOT optimal, and I want to come back and figure something out...

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        6.914 |                       3.985 |
| **Part One** |                         87.345 |                       5.423 |
| **Part Two** |                         173.330 |                       23.548 |
| **TOTAL**    |                     **267.589** |                   **32.956** |

** *Ran each part 1000 times and averaged the run times to get final execution time*

#### Time Complexity

$\mathcal{O}(n^4)$...

$\mathcal{O}(n^4)$...

$\mathcal{O}(n^4)$...oh man...I need to come back to this one, for sure.

#### Possible Improvements

Not sure yet...need to think on it, but SOMETHING needs done.
