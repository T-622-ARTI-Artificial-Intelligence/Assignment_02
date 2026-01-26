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
      }""" % (str(self.turned_on),
              str(self.robot_position),
              str(self.robot_orientation),
              str(self.dirts_positions))

    def __hash__(self):
        return hash((
            self.turned_on,
            self.robot_position,
            self.robot_orientation,
            frozenset(self.dirts_positions)
        ))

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
        all_positions = list(itertools.product(
            range(1, self._width+1),
            range(1, self._height+1)
        ))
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
        """returns the starting state with robot at home and off"""
        return State(False, self._home, self._orientation, self._dirts)

    def is_wall_in_front(self, state):
        """Checks if the robot is facing a wall"""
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
            raise Exception("Unknown orientation %s" %
                            str(state.robot_orientation))

    def get_legal_actions(self, state):
        actions = []
        if not state.turned_on:
            actions.append("TURN_ON")
        else:
            # should be only possible when agent has returned home
            if self._home == state.robot_position: 
                actions.append("TURN_OFF")
            
            # should be only possible if there is dirt in the current position
            if state.robot_position in state.dirts_positions: 
                actions.append("SUCK")
                
            # should be only possible when next position is inside the grid (avoid bumping in walls)
            if not self.is_wall_in_front(state): 
                actions.append("GO")
            actions.append("TURN_LEFT")
            actions.append("TURN_RIGHT")
        return actions

    def get_next_state(self, state, action):
        """returns the new state after an action is taken"""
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
                next_position = (
                    state.robot_position[0], state.robot_position[1] + 1)
            elif state.robot_orientation == Orientation.EAST:
                next_position = (
                    state.robot_position[0] + 1, state.robot_position[1])
            elif state.robot_orientation == Orientation.SOUTH:
                next_position = (
                    state.robot_position[0], state.robot_position[1] - 1)
            elif state.robot_orientation == Orientation.WEST:
                next_position = (
                    state.robot_position[0] - 1, state.robot_position[1])
            return State(
                turned_on=state.turned_on,
                position=next_position,
                orientation=state.robot_orientation,
                dirts_positions=state.dirts_positions
            )
        elif action == "SUCK":
            # sucks dirt
            if state.robot_position in state.dirts_positions:
                new_dirts = list(state.dirts_positions)
                new_dirts.remove(state.robot_position)
                return State(
                    state.turned_on,
                    state.robot_position,
                    state.robot_orientation,
                    new_dirts)
            else:
                # sucks air
                return State(
                    turned_on=state.turned_on,
                    position=state.robot_position,
                    orientation=state.robot_orientation,
                    dirts_positions=state.dirts_positions
                )
        else:
            raise Exception("Unknown action %s" % str(action))

    def get_cost(self, state, action):
        """returns cost of action taken in current state"""
        if action == "TURN_OFF" and state.robot_position != self._home:
            return 100 + 50 * len(state.dirts_positions)
        if action == "TURN_OFF" and len(state.dirts_positions) > 0:
            return 1 + 50 * len(state.dirts_positions)
        if action == "SUCK":
            if state.robot_position not in state.dirts_positions:
                return 5
            return 1

        return 1

    def is_goal_state(self, state):
        """checks if the state is a success state(all clean, off, home)"""
        is_home = state.robot_position == self._home
        is_all_clean = len(state.dirts_positions) == 0
        is_off = not state.turned_on

        return is_home and is_all_clean and is_off

##############


def expected_number_of_states(width, height, nb_dirts):
    """gets the upper bound of possible states"""
    total_positions = width * height
    status = 2  # on or off
    dirt_states = 2 ** nb_dirts
    orientation = 4  # possible orientations

    return total_positions * orientation * status * dirt_states
