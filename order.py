class Order:
    """This class represents a customer order"""
    def __init__(self, recipe_name: str, recipes: dict):
        self.recipe_name=recipe_name
        self.recipe=recipes
        self.time_left = self.time_limit

    @property
    def recipe_name(self) -> str:
        return self.__recipe_name

    @recipe_name.setter
    def recipe_name(self, value: str):
        if not isinstance(value, str):
            raise TypeError("The recipe name must be a string")
        self.__recipe_name = value

    @property
    def recipe(self) -> dict:
        return self.__recipe

    @recipe.setter
    def recipe(self, value: dict):
        if not isinstance(value, dict):
            raise TypeError("The recipe must be a dictionary")
        self.__recipe = value

    @property
    def time_left(self)->int:
        return self.__time_left

    @time_left.setter
    def time_left(self, value: int):
        if not isinstance(value, int):
            raise TypeError("The time left must be an integer")
        elif value<0:
            raise ValueError("The time left must be a non-neg integer")
        else:
            self.__time_left = value

    @property 
    def points(self)->int:
        return self.recipe["points"]

    @property 
    def equipment(self)->str:
        return self.recipe["equipment"]

    @property 
    def ingredients(self)->list:
        return self.recipe["ingredients"]

    @property 
    def time_limit(self)->int:
        return self.recipe["time_limit"]

    @property 
    def penalty(self)->int:
        return self.recipe["penalty"]

    def __str__(self):
        return self.recipe_name
