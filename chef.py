class Chef:
    def __init__(self, x: int, y: int):
        """ Receives the chef's starting position in pixels
        """
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y

    def move(self, direction: str):
        """ Moves the chef one tile in the given direction. X and Y are private attributes
        and a setter could cause problems so it is better to define this method and call it 
        from Board which is the file with the pyxel library 
        """
        if direction == "up":
            self.__y -= 16
        elif direction == "down":
            self.__y += 16
        elif direction == "left":
            self.__x -= 16
        elif direction == "right":
            self.__x += 16
        else:
            raise ValueError("The given direction is not valid")
        