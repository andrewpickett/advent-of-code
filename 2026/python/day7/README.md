# Approach
### Data format

Ok, so this is kind of a hot mess because I kept trying things over and over and some things worked, but then I needed to change things, but I didn't want to break the old things, and so the data format ended up being pretty gross.

Long story short, I read each line of the file and I parse it into instructions that I can simply read for part 1 (see approach below). This was great, but then after I came up with my approach for part 2 (see below), I needed to also save each instruction as an "equation". These equations are in the form of a `tuple` with this format:

```text
(
    {
        'label1': Fraction,     // This is a dictionary of all the coefficients of the variables for the matrix
        'label2': Fraction,
        ...
    },
    Fraction,                   // This is the 'x' coordinate for the equation result
    Fraction                    // This is the 'y' coordinate for the equation result
)
```

So I store those `tuple`s in the data dictionary along with the instructions I needed for part 1. I then added a target field to say which variable I need to search for at the end.

#### Time Complexity

Should just be $\Theta(n)$ for $n$ being the number of instructions

### Part 1
> _What are the coordinates of the SHOVEL?_

Once I had the input in the format that I wanted, this was pretty simiple. I just wrote a recursive function that computes the values for any of the variable placeholders and bubbles that value up to do whatever operation is needed to calculate. It's pretty simple, but when I get a complete "calculation" done (which means a full line of the input with no unknowns), I add it to a map...Once it's fully populated, I just lookup in the map where `SHOVEL` is.

...that line of `G is +0,-0 from H` definitely started making my spidey-sense tingle. Neither `G` nor `H` were defined anywhere else...so this line just seems pointless...why is it there?!?!

#### Time Complexity

This part of the program, I believe, should be $\mathcal{O}(n)$ where $n$ is the number of relationships creating the graph. It could spiral and be pretty bad (maybe $n^2$), but because there are decent number of the "at" relationships, it will help collapse the chain pretty quickly.

### Part 2
> _What are the coordinates of the X?_

Ok...this was cryptic for sure! I obviously tried just getting `X` instead of `SHOVEL`, but knew that probably wouldn't work. I was right. It just started spinning.

I then thought maybe he was being sneaking and that maybe all of the coordinates that we found for all of the variables would form an `X` somewhere if you plotted all of them!

So I wrote code to do that. It wasn't pretty, but it definitely output a grid that shows me where every variable is located!

...yeah...there were no `X`s anywhere. Nothing even close. So...that's not what it was.

I then decided to actually see why my code was spinning and not finishing when I tried to calculate `X`. Turns out it has it runs into a situation where you have 2 of the variables that depend on each other, but neither can solve the other. For example, something like this would not be solvable with my recursive approach:

```text
B is between A and C
A is +2,+4 from C
B is at 11,22
```

We can certainly figure it out ourselves (we know `A` is `2,4` away from `C` and `B` is between `A` and `C`, which means `B` is `1,2` away from `C`...and `B` is `11,22`). So we know
* `C = (10,20)`
* `B = (11,22)`
* `A = (12,24)`

Neat! The problem is, with the recursive method I wrote, it would never be able to resolve this because it's not "smart enough" to take multiple steps of reasoning to figure it out. Ok...so...what can we do?

Well the problem above is essentially just a system of equations -- 3 equations with 3 unknowns. I decided to take a look at the format of the rules again and rewrite them mathematically. When I did so, the above problem becomes:

1. $B=\frac{A+C}{2}$
2. $A=C+(2,4)$
3. $B=(11,22)$

Which can be solved by substitution

* $(11,22)=\frac{C+(2,4)+C}{2}$ `Substitute B and A from equations 2 and 3`
* $(22,44)=2C+(2,4)$ `Multiply by 2 and combine terms`
* $(20,40)=2C$ `Subtract`
* $(10,20)=C$ `Divide`

So knowing `C` and `B`, we plug in our values to figure out `A`. Ok...so, time to break out the linear algebra!!

Alright, dusting off the old brain-cells, I knew there was an algorithm with matrices to calculate systems of equations, but I couldn't remember the name (turns out it was Gaussian Elimination...or [Gauss-Jordan Elimination](https://en.wikipedia.org/wiki/Gaussian_elimination#Example_of_the_algorithm) to be more specific).

Basically, you can represent the equations as a matrix, and then reduce the matrix to row echelon form, which then gives you the values for each variable. You first have to write each equation with all of the variables on the left and the constant on the right. Using the example above, we can write the equations like this:
```text
2B - A - C = 0
A - C = (2,4)
B = (11,22)
```
Which we then write in matrix form as:

$`\begin{bmatrix} A & B & C \\ -1 & 2 & -1 & 0 \\ 1 & 0 & -1 & (2,4) \\ 0 & 1 & 0 & (11,22) \end{bmatrix}`$

The basic gist of the algorithm is to reduce to row echelon form by performing simple operations on each row as a whole. You can multiply rows by scalars, add/subtract rows from other rows, and swap rows. The goal is to get only `1`s down the diagonals. So again, for this example:

| Operation | Resulting Matrix |
| --- | --- |
| Multiply equation 1 by $-1$ | $`\begin{bmatrix} A & B & C & \\ 1 & -2 & 1 & (0,0) \\ 1 & 0 & -1 & (2,4) \\ 0 & 1 & 0 & (11,22) \end{bmatrix}`$ |
| Subtract equation 1 from equation 2 | $`\begin{bmatrix} A & B & C & \\ 1 & -2 & 1 & (0,0) \\ 0 & 2 & -2 & (2,4) \\ 0 & 1 & 0 & (11,22) \end{bmatrix}`$ |
| Swap equation 2 and 3 | $`\begin{bmatrix} A & B & C \\ 1 & -2 & 1 & (0,0) \\ 0 & 1 & 0 & (11,22) \\ 0 & 2 & -2 & (2,4) \end{bmatrix}`$ |
| Add 2*equation 2 to equation 1 | $`\begin{bmatrix} A & B & C \\ 1 & 0 & 1 & (22,44) \\ 0 & 1 & 0 & (11,22) \\ 0 & 2 & -2 & (2,4) \end{bmatrix}`$ |
| Multiply equation 3 by $\frac{1}{2}$ | $`\begin{bmatrix} A & B & C \\ 1 & 0 & 1 & (22,44) \\ 0 & 1 & 0 & (11,22) \\ 0 & 1 & -1 & (1,2) \end{bmatrix}`$ |
| Subtract equation 2 from equaton 3 | $`\begin{bmatrix} A & B & C \\ 1 & 0 & 1 & (22,44) \\ 0 & 1 & 0 & (11,22) \\ 0 & 0 & -1 & (-10,-20) \end{bmatrix}`$ |
| Multiply equation 3 by $-1$ | $`\begin{bmatrix} A & B & C \\ 1 & 0 & 1 & (22,44) \\ 0 & 1 & 0 & (11,22) \\ 0 & 0 & 1 & (10,20) \end{bmatrix}`$ |
| Subtract equation 3 from equation 1 | $`\begin{bmatrix} A & B & C \\ 1 & 0 & 0 & (12,24) \\ 0 & 1 & 0 & (11,22) \\ 0 & 0 & 1 & (10,20) \end{bmatrix}`$ |

And there we have it! Reading that you can see that `A = (12,24)`, `B = (11,22)`, and `C = (10,20)`!! How cool is that?!

_*Side note:* Getting those matrices to show up in a table cell within the markdown took me almost as long as this entire puzzle...stupid formatting..._

Alright, so then it becomes the challenge of actually coding this algorithm. This is really ugly, but basically, I first just convert all of the input lines into equations that I can use. This ends up being essentially the left hand coefficients mapped to their variable and then the right hand x and y values.

Ok, so the basic algorithm comes down to go through each equation and simplify it into the best form we can. Something like this:
1. Remove any zero-coefficient terms as they're just noise.
2. Replace every variable that we have already simplified in the updated equation.
   1. This is effectively doing the scalar multiplication and addition of rows together.
   2. This will update all of the coefficients in the current equation as well as the `x` and `y` values.
3. Find the next pivot (left-most non-zero entry)
4. Replace any existing rows with that pivot value.

Once it's complete, our data should be in row echelon form, and so we can just lookup our `X` value.

One thing to note, I struggled for a while because I was just doing division/multiplication on the values and it ended up giving me some floating point issues...so I changed it to use direct fractions. I could have done tuples, but I felt for explicitly algebraic algorithms, fraction made more sense.

#### Time Complexity

Honestly, not really sure here -- I'm thinking $\mathcal{O}(n^3)$ since I do have to go over the instructions a whole lot back and forth to do the replacements.

# Results

|              | Exec. Time (ms) - Python 3.14 | Exec. Time (ms) - PyPy 3.12 |
|--------------|------------------------------:|----------------------------:|
| **Get Data** |                        1.602 |                       0.907 |
| **Part One** |                         0.052 |                       0.041 |
| **Part Two** |                         29.920 |                       8.388 |
| **TOTAL**    |                     **31.574** |                   **9.336** |

** *Ran each part 20,000 times and averaged the run times to get final execution time*

#### Time Complexity

$\mathcal{O}(n^3)$. Ick.

#### Possible Improvements

Probably a better way to implement the Gauss-Jordan algorithm...but this works, so I'm just going to run with it.
