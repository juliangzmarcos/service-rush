# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# INGREDIENT
# - Lower zone: tomato and potato, which must be chopped.
# - Upper zone: onion and chorizo, which must be chopped, and egg, which goes
#   straight in.
# - "Each ingredient can be whole, chopped or blended, and raw or cooked."
# - "Each unit is used up when it joins a preparation, so two orders that need the
#   same ingredient need two units."
# - Sprint 1: "ingredients may have a sprite when raw, another when chopped and
#   another when blended."
# - Your class from the lab of 10 Nov: ../../apuntes/proyecto-final-pyxel.md, section 8.


class Ingredient:
    """ This class contains an ingredient. It has a name and an image.
    The image is a read only attribute that depends on the name. In the
    future the image will depend also on the state of the ingredient: chopped,
    cooked, etc. """
    def __init__(self, name: str, x: int, y: int):
        self.name = name
        self.x = x
        self.y = y
        #we've added a preparation attribute 
        self.preparation='whole'


    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str):
        NAMES = ('chorizo', 'potato', 'onion', 'tomato', 'egg')
        if not isinstance(value, str):
            raise TypeError("The name of the ingredient must be a str")
        elif value.lower() not in NAMES:
            raise ValueError("The valid names are " + str(NAMES))
        else:
            self.__name = value.lower()

    @property
    def x(self) -> int:
        return self.__x

    @x.setter
    def x(self, value: int):
        if not isinstance(value, int):
            raise TypeError("The x coordinate must be an integer")
        elif value < 0:
            raise ValueError("The x coordinate must be a positive integer")
        else:
            self.__x = value

    @property
    def y(self) -> int:
        return self.__y

    @y.setter
    def y(self, value: int):
        if not isinstance(value, int):
            raise TypeError("The y coordinate must be an integer")
        elif value < 0:
            raise ValueError("The y coordinate must be a positive integer")
        else:
            self.__y = value

    #the preparation attribute's properties and setters:
    @property
    def preparation(self) -> str:
        return self.__preparation

    @preparation.setter
    def preparation(self, value: str):
        PREPARATION = ('whole', 'chopped')

        if not isinstance(value, str):
            raise TypeError("The preparation state of the ingredient must be a str")
        elif value.lower() not in PREPARATION:
            raise ValueError("The valid preparation states are " + str(PREPARATION))
        elif self.name=="egg" and value.lower()=="chopped":
            raise ValueError("The egg cannot be chopped")
        else: 
            self.__preparation = value.lower()

    @property
    def image(self) -> tuple:
        # We use a dictionary to map the name of the ingredient to its image.
        # It would be better if the images are read from a file in the Board
        # class and given asa parameter to the init
        IMAGES_RAW = {
            "tomato": (0, 0, 16, 16, 16),
            "potato": (0, 16, 16, 16, 16),
            "onion": (0, 32, 16, 16, 16),
            "chorizo": (0, 48, 16, 16, 16),
            "egg": (0, 64, 16, 16, 16),
        }
        #we added a image dictionary for the chopped states
        IMAGES_CHOPPED = {
                    "tomato": (0, 0, 32, 16, 16),
                    "potato": (0, 16, 32, 16, 16),
                    "onion": (0, 32, 32, 16, 16),
                    "chorizo": (0, 48, 32, 16, 16),
                }
        #if and else to return either the raw or chopped image
        if self.preparation=="whole":
            return IMAGES_RAW[self.name]
        else:
            return IMAGES_CHOPPED[self.name]
        
    

    def __str__(self):
        return f"Ingredient: {self.name}, position: ({self.x}, {self.y}), preparation: {self.preparation}"

    def __repr__(self):
        return self.__str__()

