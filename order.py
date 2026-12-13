class Order:
    """This class represents a customer order and stores its recipe and remaining time"""

    def __init__(self, recipe_name: str, recipe: dict):
        """Initializes an order using its recipe and sets its countdown."""
        self.recipe_name=recipe_name
        self.recipe=recipe
        self.time_left = self.time_limit

    @property
    def recipe_name(self) -> str:
        """returns the name of the recipe associated with the order."""
        return self.__recipe_name

    @recipe_name.setter
    def recipe_name(self, value: str):
        """Sets the recipe name after checking that it is a string."""
        if not isinstance(value, str):
            raise TypeError("The recipe name must be a string")
        self.__recipe_name = value

    @property
    def recipe(self) -> dict:
        """Returns the recipe information associated with the order."""
        return self.__recipe

    @recipe.setter
    def recipe(self, value: dict):
        """Sets the recipe after checking that it is a dictionary"""
        if not isinstance(value, dict):
            raise TypeError("The recipe must be a dictionary")
        self.__recipe = value

    @property
    def time_left(self)->int:
        """Returns the remaining time for the order"""
        return self.__time_left

    @time_left.setter
    def time_left(self, value: int):
        """Updates the remaining time after checking that it is a valid non-negative int."""
        if not isinstance(value, int):
            raise TypeError("The time left must be an integer")
        elif value<0:
            raise ValueError("The time left must be a non-neg integer")
        else:
            self.__time_left = value

    @property 
    def points(self)->int:
        """returns the points associated with the order"""
        return self.recipe["points"]

    @property 
    def equipment(self)->str:
        """returns the equipment associated with the order"""
        return self.recipe["equipment"]

    @property 
    def ingredients(self)->list:
        """Returns the ingredients associated with the order"""
        return self.recipe["ingredients"]

    @property 
    def time_limit(self)->int:
        """Returns the time limit associated with the order."""
        return self.recipe["time_limit"]

    @property 
    def penalty(self)->int:
        """Returns the penalty associated with the order"""
        return self.recipe["penalty"]

    def __str__(self):
        """Returns the recipe name as the string representation of the order."""
        return self.recipe_name
