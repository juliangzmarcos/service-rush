class Order:
    """This class represents a customer order"""
    def __init__(self, recipe_name: str):
        self.recipe_name=recipe_name

    @property 
    def recipe(self)->dict:
        return RECIPES[self.recipe_name]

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
