class Ingredient:
    """ This class contains an ingredient. It has a name and an image.
    The image is a read only attribute that depends on the name. In the
    future the image will depend also on the state of the ingredient: chopped,
    cooked, etc. """
    def __init__(self, name: str):
        self.name = name
        self.preparation = 'whole'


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

    def __str__(self):
        return f"Ingredient: {self.name}, preparation: {self.preparation}"

    def __repr__(self):
        return self.__str__()

    def chop(self):
        if self.name == "egg":
            raise ValueError("Eggs cannot be chopped")
        else:
            self.preparation = "chopped"
