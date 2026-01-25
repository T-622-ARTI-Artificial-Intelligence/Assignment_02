from enum import IntEnum
import math
import random
import itertools

##############

class Orientation(IntEnum):
  NORTH = 0
  EAST = 1
  SOUTH = 2
  WEST = 3

  # this allows things like: Orientation.NORTH + 1 == Orientation.EAST
  def __add__(self, i):
    orientations = list(Orientation)
    return orientations[(int(self) + i) % 4]

  def __sub__(self, i):
    orientations = list(Orientation)
    return orientations[(int(self) - i) % 4]

##############

class State:
  # Note, that you do not necessarily have to use this class if you find a
  # different data structure more useful as state representation.

  # DONE: add other attributes that store necessary information about a state of the environment
  #       Only information that can change over time should be kept here.
  turned_on = False
  robot_position = (0, 0)
  robot_orientation = Orientation.NORTH
  dirts_positions = []

  def __init__(self, turned_on, position, orientation, dirts_positions):
    self.turned_on = turned_on
    self.robot_position = position
    self.robot_orientation = orientation
    self.dirts_positions = dirts_positions
    return

  def __str__(self):
    # DONE: modify as needed
    return """State {
      turned_on: %s
      robot_position: %s
      robot_orientation: %s
      dirts_positions: %s
      }""" % (str(self.turned_on), str(self.robot_position), str(self.robot_orientation), str(self.dirts_positions))

  def __hash__(self):
    return hash((self.turned_on, self.robot_position, self.robot_orientation, frozenset(self.dirts_positions)))

  def __eq__(self, o):
    if not isinstance(o, State):
      return False
    return (self.turned_on == o.turned_on and
            self.robot_position == o.robot_position and
            self.robot_orientation == o.robot_orientation and
            set(self.dirts_positions) == set(o.dirts_positions))

############## 

class Environment:
  # DONE: add other attributes that store necessary information about the environment
  #       Information that is independent of the state of the environment should be here.
  _width = 0
  _height = 0
  _home = None
  _dirts = [] 
  _orientation = Orientation.NORTH
  
  def __init__(self, width, height, nb_dirts):
    self._width = width
    self._height = height
    # DONE: randomly initialize an environment of the given size
    # That is, the starting position, orientation and position of the dirty cells should be (somewhat) random.
    # for example as shown here:
    # generate all possible positions
    all_positions = list(itertools.product(range(1, self._width+1), range(1, self._height+1)))
    # randomly choose a home location
    home = random.choice(all_positions)
    # randomly choose locations for dirt
    dirts = random.sample(all_positions, nb_dirts)
    orientation = random.choice(list(Orientation))
    
    self._home = home
    self._dirts = dirts
    self._orientation = orientation
    
    return

  def get_initial_state(self):
    return State(False, self._home, self._orientation, self._dirts)


  def is_wall_in_front(self, state):
    x, y = state.robot_position
    if state.robot_orientation == Orientation.NORTH:
      return y == self._height
    elif state.robot_orientation == Orientation.EAST:
      return x == self._width
    elif state.robot_orientation == Orientation.SOUTH:
      return y == 1
    elif state.robot_orientation == Orientation.WEST:
      return x == 1
    else:
      raise Exception("Unknown orientation %s" % str(state.robot_orientation))
    
  def get_legal_actions(self, state):
    actions = []
    if not state.turned_on:
      actions.append("TURN_ON")
    else:
      if self._home == state.robot_position: # should be only possible when agent has returned home
        actions.append("TURN_OFF")
      
      if state.robot_position in state.dirts_positions: # should be only possible if there is dirt in the current position
        actions.append("SUCK")
        
      if not self.is_wall_in_front(state): # should be only possible when next position is inside the grid (avoid bumping in walls)
        actions.append("GO")
      actions.append("TURN_LEFT")
      actions.append("TURN_RIGHT")
    return actions

  def get_next_state(self, state, action):
    if action == "TURN_ON":
      return State(
        turned_on=True,
        position=state.robot_position,
        orientation=state.robot_orientation,
        dirts_positions=state.dirts_positions
      )
    elif action == "TURN_OFF":
      return State(
        turned_on=False,
        position=state.robot_position,
        orientation=state.robot_orientation,
        dirts_positions=state.dirts_positions
      )
    elif action == "TURN_LEFT":
      return State(
        turned_on=state.turned_on,
        position=state.robot_position,
        orientation=state.robot_orientation - 1,
        dirts_positions=state.dirts_positions
      )
    elif action == "TURN_RIGHT":
      return State(
        turned_on=state.turned_on,
        position=state.robot_position,
        orientation=state.robot_orientation + 1,
        dirts_positions=state.dirts_positions
      )
    elif action == "GO":
      next_position = state.robot_position
      if state.robot_orientation == Orientation.NORTH:
        next_position = (state.robot_position[0], state.robot_position[1] + 1)
      elif state.robot_orientation == Orientation.EAST:
        next_position = (state.robot_position[0] + 1, state.robot_position[1])
      elif state.robot_orientation == Orientation.SOUTH:
        next_position = (state.robot_position[0], state.robot_position[1] - 1)
      elif state.robot_orientation == Orientation.WEST:
        next_position = (state.robot_position[0] - 1, state.robot_position[1])
      return State(
        turned_on=state.turned_on,
        position=next_position,
        orientation=state.robot_orientation,
        dirts_positions=state.dirts_positions
      )
    elif action == "SUCK":
      new_dirts = state.dirts_positions.copy()
      new_dirts.remove(state.robot_position)
      return State(
        turned_on=state.turned_on,
        position=state.robot_position,
        orientation=state.robot_orientation,
        dirts_positions=new_dirts
      )
    else:
      raise Exception("Unknown action %s" % str(action))

  def get_cost(self, state, action):
    
    if action == "TURN_OFF" and len(state.dirts_positions) > 0:
      return 1 + 50 * len(state.dirts_positions) 
    if action == "TURN_OFF" and state.robot_position != self._home:
      return 100 + 50 * len(state.dirts_positions)
    if action == "SUCK" and state.robot_position not in state.dirts_positions:
      return 5
        
    return 1

  def is_goal_state(self, state):
    is_home = state.robot_position == self._home
    is_all_clean = len(state.dirts_positions) == 0
    is_off = not state.turned_on
    
    return is_home and is_all_clean and is_off

##############

def expected_number_of_states(width, height, nb_dirts):
  
  
  total_positions = width * height

  if nb_dirts <= total_positions // 2:
    # Sum of combinations C(n,k) for smaller nb_dirts
    dirt_combinations = sum(math.comb(total_positions, k) for k in range(nb_dirts + 1))
  else:
    # For large nb_dirts, to save computation, use the complementary count
    dirt_combinations = 2 ** total_positions
  
  # Total upper bound
  upper_bound = 2 * total_positions * 4 * dirt_combinations


  return upper_bound