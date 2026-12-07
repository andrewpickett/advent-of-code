# Approach
### Data format

Alright, so creating the data structure is the important piece here, again. Since it's just a weighted graph, I created a
dictionary that has each city and their destinations like this:
```json
{
	"city_a": {
		"city_b": 1234,
		"city_c": 4321,
		"city_d": 111
	},
	"city_b": {
		"city_a": 1234,
		"city_d": 88
	}
}
```
While iterating over the input file, we add cities to the map and then add where they are connected to with their distance.
Whenever we add one one direction, we have to make sure to add it the other, so that way it becomes bi-directional.

#### Time Complexity

This part is $\Theta(n)$ where $n$ is the number of lines in the file since we read through each of them to build our map.

### Part 1
> _What is the distance of the shortest route?_

Ok, so now that we have our graph as a map object, we can begin the algorithm to find the answer...and graph traversals are
typically recursive. So that's what I did. Basically I did a depth first search starting from each node and "ending" when all nodes are
in my "visited" list.

I then picked the lowest total value. Since I didn't need to keep track of the actual path traversed, and only the weight,
it was pretty simple to track.

#### Time Complexity

This is doing a full map/path traversal on the input. So if we assume every city is connected to every other city, the total complexity
ends up being $\mathcal{O}(n!)$ where $n$ is the number of cities in the input.

Fortunately, we only have a relatively small number of cities in our input...if there were a lot, this approach would start crawling really fast.

### Part 2
> _What is the distance of the longest route?_

...Well, it's exactly the same, but instead of finding minimum value, just find the maximum. Same algorithm, though.

#### Time Complexity

Exactly the same as above: $\mathcal{O}(n!)$

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                         0.045 |                       0.070 |
| **Part One** |                         48.367 |                       20.127 |
| **Part Two** |                         58.724 |                       18.195 |
| **TOTAL**    |                     **107.136** |                   **38.392** |

** *Ran each part 20000 times and averaged the run times to get final execution time*

#### Time Complexity

Again: $\mathcal{O}(n!)$

#### Possible Improvements

I could likely do some dynamic programming/memoization in order to help optimize this. I may do that when I come back around to it.
