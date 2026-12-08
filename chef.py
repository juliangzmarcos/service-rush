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