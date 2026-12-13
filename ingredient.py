class Ingredient:
    """This class represents an ingredient and stores its name and preparation state"""
    def __init__(self, name: str):
        """Initializes an ingredient with its name and raw preparation state"""
        self.name = name
        self.preparation = 'raw'


    @property
    def name(self) -> str:
        """Returns the name of the ingredient"""
        return self.__name

    @name.setter
    def name(self, value: str):
        """sets the ingredient name after checking that it is one of their allowed names"""
        NAMES = ('chorizo', 'onion', 'egg', 'potato', 'tomato')
        if not isinstance(value, str):
            raise TypeError("the name of the ingredient must be a str")
        elif value.lower() not in NAMES:
            raise ValueError("The accepted names are " + str(NAMES))
        else:
            self.__name = value.lower()

    @property
    def preparation(self) -> str:
        """Returns the current preparation state of the ingredient"""
        return self.__preparation

    @preparation.setter
    def preparation(self, value: str):
        """Sets the preparation state after checking that it is valid"""
        PREPARATION = ('raw', 'chopped')

        if not isinstance(value, str):
            raise TypeError("the preparation state of the ingredient must be a str")
        elif value.lower() not in PREPARATION:
            raise ValueError("The accepted preparation states are " + str(PREPARATION))
        else: 
            self.__preparation = value.lower()

    def __str__(self):
        """returns the ingredient name and its preparation state as a string"""
        return f"Ingredient: {self.name}, preparation: {self.preparation}"

    def __repr__(self):
        """Returns the string representation of the ingredient"""
        return self.__str__()

    def chop(self):
        """Changes the preparation state to chopped unless the ingredient is an egg"""
        #eggs cannot be chopped, so their preparation state remains unchanged
        if self.name != "egg":
            self.preparation = "chopped"
