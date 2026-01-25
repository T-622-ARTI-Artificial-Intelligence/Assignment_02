# Artificial Intelligence – Assignment II
---
## Group 26
### Marcin Widuch
### Óli Daníel Brynjarsson
---
# Task 1
# Task 2
# Task 3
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
- Robot can **GO** only of there is no wall in front of him since it would be a waste of move cost
- Robot can always **TURN_LEFT** and **TURN_RIGHT**, however there is a place for improvement to allow only rotation to the shortest direction.
- SUCK should be only possible if standing on dirty spot
- **TURN_OFF** should be available only of all tiles are clean and if robot is at the starting position
- **TURN_ON** - only of `turn_on` is false

If all the rules for available actions will be followed, the cost of each action will always be 1.


# Task 4
Code in `environment.py`
# Task 5
Code in `environment.py`
# Task 6
# Task 7\*
# Task 8\*
