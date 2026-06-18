
class Rover():

  def __init__(self, x, y, facing_direction):
    self.current_position = (x, y)
    self.facing_direction = facing_direction
  
  def execute(self, command):
    x, y = self.current_position
    if command == "f":
      self.current_position = (x, y + 1)
    if command == "r":
      self.current_position = (x + 1, y)
    if command == "b":
      self.current_position = (x, y - 1)
    if command == "l":
      self.current_position = (x - 1, y)


