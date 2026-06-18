from app.mars_rover import Rover

def test_rover_moves_forward():
  #Setup
  rover = Rover(0, 0, "N")
  #Action
  rover.execute("f")
  #Assert
  assert rover.current_position == (0, 1)
  assert rover.facing_direction == "N"

def test_rover_moves_forward_from_current_position():
  #Setup
  rover = Rover(2, 3, "N")
  #Action
  rover.execute("f")
  #Assert
  assert rover.current_position == (2, 4)
  assert rover.facing_direction == "N"

def test_rover_moves_to_the_right():
  #Setup
  rover = Rover(0, 0, "N")
  #Action
  rover.execute("r")
  #Assert
  assert rover.current_position == (1, 0)
  assert rover.facing_direction == "N"


# f -> y + 1
# r -> x + 1
# b -> y - 1
# l -> x - 1

def test_rover_moves_to_the_back():
  #Setup
  rover = Rover(0, 0, "N")
  #Action
  rover.execute("b")
  #Assert
  assert rover.current_position == (0, -1)
  assert rover.facing_direction == "N"

def test_rover_moves_to_the_left():
  #Setup
  rover = Rover(0, 0, "N")
  #Action
  rover.execute("l")
  #Assert
  assert rover.current_position == (-1, 0)
  assert rover.facing_direction == "N"
