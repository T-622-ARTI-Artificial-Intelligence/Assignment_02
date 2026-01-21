from enum import IntEnum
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

  # TODO: add other attributes that store necessary information about a state of the environment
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
    # TODO: modify as needed
    return "State(%s)" % (str(self.turned_on),)

  def __hash__(self):
    # TODO: modify as needed
   return 1

  def __eq__(self, o):
    # TODO: modify as needed
    return self is o

##############

class Environment:
  # TODO: add other attributes that store necessary information about the environment
  #       Information that is independent of the state of the environment should be here.
  _width = 0
  _height = 0
  _home = None
  _dirts = [] # NOTE think if better keep positions here and check with bools or remove dirty spots directly in the state
  _orientation = Orientation.NORTH
  
  def __init__(self, width, height, nb_dirts):
    self._width = width
    self._height = height
    # TODO: randomly initialize an environment of the given size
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
    # TODO: check conditions to avoid useless actions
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
      return State(turned_on=True, *state)
    elif action == "TURN_OFF":
      return State(turned_on=False, *state)
    elif action == "TURN_LEFT":
      return State(orientation=state.robot_orientation - 1, *state)
    elif action == "TURN_RIGHT":
      return State(orientation=state.robot_orientation + 1, *state)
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
      return State(position=next_position ,*state)
    elif action == "SUCK":
      new_dirts = state.dirts_positions.copy()
      new_dirts.remove(state.robot_position)
      return State(dirts_positions=new_dirts, *state)
    else:
      raise Exception("Unknown action %s" % str(action))

  def get_cost(self, state, action):
    # TODO: return correct cost of each action
    return 1

  def is_goal_state(self, state):
    # TODO: correctly implement the goal test
    is_home = state.robot_position == self._home
    is_all_clean = len(state.dirts_positions) == 0
    is_off = not state.turned_on
    
    return is_home and is_all_clean and is_off

##############

def expected_number_of_states(width, height, nb_dirts):
  # TODO: return a reasonable upper bound on number of possible states
  return 2
