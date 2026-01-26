# Artificial Intelligence – Assignment II
---
## Group 26
### Marcin Widuch
### Óli Daníel Brynjarsson
---
# Task 1
>. (10 points) Many environments have the property that there are several paths that lead to
the same state. Which of the search algorithms that we covered in class (breadth-first, depthfirst and uniform-cost search) benefit from detecting repeated states? For each algorithm give
a short explanation how detecting repeated states can make it better (is it faster, use less
memory, etc?).
--------------
They all benefit in some ways from it

 BFS - saves on memory and on time, it explores layer by layer and will often encounter the same node via different paths. With detection we could skip these duplicates and avoid excessive memory usage. 

DFS - Prevents infinite loops where the algorithm can get stuck if there is no detection. Detecting the repeated state allows it to eliminate that branch if it hits a state already on the current path.

UCS - Optimal and effecient with detection. It finds the cheapest path and should only re open a state if the new path is cheaper than the previous one. by tracking states and costs it avoids re opening expensive and redundant paths. speeding up the search for optimal solution. 
# Task 2
>(10 points) Which data structure is typically used for detecting repeated states and why?
--------------
A hash map is most typically used for this. It allows to directly look at a "bucket"/slot and so it has O(1) time complexity for lookups and less importantly insertions which is crucial in search algorithms since you are checking for repeated states on every single node that gets expanded. In comparison something like a list would quickly become a time hog since it has O(n) for lookups. 
# Task 3
>(10 points) Develop a model of the environment (on paper). What constitutes a state of the
environment? What is a successor state resulting of executing an action in a certain state?
Which action is legal under which conditions? What is the cost of the actions?
Maybe you can abstract from certain aspects of the environment to make the state space in
your model smaller. Think about, which properties of the environment can change and which
stay constant for a given environment. Only the properties that change should be part the
state. Also think about which actions should (not) be possible in which situation.
--------------
Our state is made of the following:
- `robot_position` - (x, y)
- `turn_on` - True/False if robot is on or off
- `robot_orientation`
- `dirts_positions` - an array of dirts positions

After executing certain actions the following is changed in the state:
- **TURN_RIGHT/TURN_LEFT** - `robot_orientation` is changed to plus/minus one
- **GO** - depending on the robot orientation, x or y is increased or decreased
- **SUCK** - if standing on the dirt spot it will remove it from the `dirts_positions` list
- **TURN_OFF/TURN_ON** - changes `turn_on` value

Legal actions:
- Robot can **GO** only of there is no wall in front of him since it would be a waste of move cost, always costs 1 
- Robot can always **TURN_LEFT** and **TURN_RIGHT**, however there is a place for improvement to allow only rotation to the shortest direction. Always costs 1
- SUCK is always possible but will cost 5 cost if the space is clean already, 1 otherwise. 
- **TURN_OFF** Always possible but costs 100 + 50*D if done at "not home" and there are D places dirty still, it costs 1 + 50*D if done at home and there are D places dirty still. It costs 1 if robot is at home position and all places are clean. 
- **TURN_ON** - only of `turn_on` is false, costs 1. 

The constant properties are the width and height of the cells or places and home position. The dynamic ones are the ones we are using and are listed at the top of this answer. 
# Task 4
> (10 points) Assume the environment has width W, height H, D dirty spots. Estimate an upper
bound on the size of the state space (number of possible states) in terms of W, H and D.
Explain your estimate!
Implement the expected_number_of_states function in environment.py or Environment.java
to return your estimate.
--------------
We have the following variables, cells that the robot can be on - robot positions(W * H), the robot can face north,south,east and west in all cells - orientations(4), the robot can either be turned off or on in all positions - power states(2), for the D initial dirt locations they can either be cleaned or dirty and in any combinations of such - dirt configurations(2**D)
These 4 variables are multiplied together to reach the upper bound of possible states which for us in  the standard 5x5(5) case is 6400, for python env_tester.py 20 we get 25600 states, it seems correct for the tests we did. 
# Task 5
>(50 points) The material for this lab contains code stubs for a model of the environment and
states as well as some code that generates all reachable states from that model. Implement
your model by implement the missing parts in the Environment and State classes.
You can test your model by running the environment tester with paramters -s N (where N
is an integer). This will run a simulation of the environment starting at the initial state and
executing a sequence of N random actions. It will print out the intermediate states and all
legal actions in each state. Check whether the printed information is what you’d expect!
If course, you should feel free to write your own code in addition, to test your model, e.g., by
writing unit tests.
Page 2
Points are awarded mainly for correct implementation of the state space model and somewhat
for efficiency (small states, fast state generation), and readability.
--------------
Code in `environment.py`
# Task 6
>(10 points) Because the state space contains cycles, we need to be able to detect repeated states.
Therefore, the State class needs to be hashable, that is, implement suitable __hash__() and
__eq__() functions. Implement those functions.
You can run the environment tester without the -s argument and it will try to generate all
reachable states in the environment. For the given problem, this should be a finite number.
The program will also check whether states hash correctly, that is, whether they can be used
as keys into a dictionary. You should test this for different environment sizes. Width, height
and number of dirt spots can be provided as additional arguments.
--------------
we tested 10 5 10 and 6 6 10 and various others and got correct results according to the cmd output.
Code in `environment.py`
# Task 7\*
>(10 bonus points)
Report and comment on the results you get when testing the hash function of your State class.
How many hash collisions and hash index collisions do you get? Is this good or bad?
--------------
basic test
6400 unique hashes (0.0% hash collisions)
5297 unique hash indizes (17.2% index collision)

7 7 10 test
401408 unique hashes (0.0% hash collisions)
333591 unique hash indizes (16.9% index collision)

7 7 11 test
802816 unique hashes (0.0% hash collisions)
667019 unique hash indizes (16.9% index collision)

Hash collision is always 0% in the tests we ran. Which is excellent and optimal. It is generating a unique signature for each unique state. 

The index collision is at 17% in these tests but we saw some tests where it went as high as 23.x%. This is good, anything close to 1/5 or 20% is good. It would be worrisome if this number was high and would slow down the lookups. But its perfectly normal for this number to be 0>, this comes from items or nodes occasionally mapping to the same "bucket". 
# Task 8\*
>8. (5 bonus points)
Why is it important to have few hash collisions if hashing is used to detect repeated states?
--------------
It makes for a worse time complexity. One of the biggest advantages of a hash map is the constant O(1) lookup. If a collusion happens of two states sharing the exact same hash, it would still work but now we waste time on comparing the two with equals or something comparable. This costs time and computer resources. It can also lead to an agent deleting a state that it thinks is repeated if the equals is not implemented correctly which can make the algorithm miss the optimal goal state. 
