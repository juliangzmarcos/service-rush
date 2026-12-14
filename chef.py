class Chef:
    """ Represent one of the two chefs; moves within their area and carries at most one dish.
    """
    def __init__(self, x: int, y: int, number: int, tile_size: int):
        """ Receives the chef's starting position in pixels and his number (1 or 2).
        """
        self.__x = x
        self.__y = y
        self.__facing = "down"
        self.__holding = None
        self.__number = number
        self.__tile_size = tile_size

    @property
    def x(self):
        """Return the chef's horizontal position in pixels.
        """
        return self.__x

    @property
    def y(self):
        """Return the chef's vertical position in pixels.
        """
        return self.__y

    @property
    def number(self):
        """Return the chef's number (1 or 2).
        """
        return self.__number

    @property
    def facing(self):
        """Return the direction the chef is facing.
        """
        return self.__facing

    @property
    def holding(self):
        """Return the item the chef is currently carrying.
        """
        return self.__holding

    @property
    def hands_free(self):
        """Return whether the chef is carrying nothing.
        """
        return self.__holding == None

    def move(self, direction: str):
        """ Moves the chef one tile in the given direction. X and Y are private attributes
        and a setter could cause problems so it is better to define this method and call it 
        from Board which is the file with the pyxel library 
        """
        if direction == "up":
            self.__y -= self.__tile_size # The chef moves one tile, which is 16 px
        elif direction == "down":
            self.__y += self.__tile_size
        elif direction == "left":
            self.__x -= self.__tile_size
        elif direction == "right":
            self.__x += self.__tile_size
        else:
            raise ValueError("The given direction is not valid")

    def next_position(self, direction: str):
        """ Returns the next position that the user is triying to go
        """
        if direction == "up":
            return ((self.__x),(self.__y - self.__tile_size))
        elif direction == "down":
            return ((self.__x),(self.__y + self.__tile_size))
        elif direction == "left":
            return ((self.__x - self.__tile_size),(self.__y))
        elif direction == "right":
            return ((self.__x + self.__tile_size),(self.__y))
        else:
            raise ValueError("The given direction is not valid")

    def turn(self, direction: str):
        """ Checks if the direction is valid and, if it is, saves it as the 
        direction the chef is facing.
        """
        if direction in ["up", "down", "left", "right"]:
            self.__facing = direction
            
        else:
            raise ValueError("The given direction is not valid")

    def facing_position(self):
        """ It returns the position of the tile in front of the chef in pixels.
        """  
        return self.next_position(self.__facing)

    def pick_up(self, item):
        """ Picks up an item, only if his hands are free, otherwise raises
        a value error"""
        if self.hands_free:
            self.__holding = item
        else:
            raise ValueError("The chef is already holding something")

    def drop(self):
        """ Leaves what the chef is carrying and returns it
        """
        item = self.__holding
        self.__holding = None
        return item