# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# DISH
# - "A preparation is served on a dish, and a dish is the only way to take anything
#   out of a piece of equipment. A dish is either empty or full, and only a full dish
#   completes an order."
# - "Each chef works with a single dish: the ingredients are added to it, taken to
#   the equipment and taken out again in the same dish."
# - Stack of dishes: lower zone, unlimited, only Chef 2 takes them.
# - Sprint 1: "Dishes should have a sprite when empty and one for each finished
#   recipe."
# - Sprint 3: "Implement carrying: one dish per chef, a dish to take anything out of
#   a piece of equipment, one element per station, and nothing dropped on the floor."


import pyxel
from ingredient import Ingredient

class Dish:
    def __init__(self, x:int, y:int):
        self.x=x
        self.y=y
        self.ingredients=[]
        self.preparation= None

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

    @property
    def image(self)->tuple:
        images={
            None : (0,0,48,16,16),
            "gazpacho" : (0,16,48,16,16),
            "spanish_omelette" : (0,32,48,16,16),
            "broken_eggs_with_chorizo" : (0,48,48,16,16),
            "blended_mess" : (0,64,48,16,16),
            "cooked_mess" : (0,80,48,16,16),}
        return images[self.preparation]


    @property
    def ingredients(self)->list:
        return self.__ingredients

    @ingredients.setter
    def ingredients(self, value:list):
            if not isinstance(value, list):
                raise TypeError("The ingredients must be a list")
            
            for ingredient in value:
                if not isinstance(ingredient, Ingredient):
                    raise TypeError("The list must contain objects in the Ingredient class")
                
            self.__ingredients = value

    #property and setter for the cooked/prepared dishes after they've been cooked in the pan or blender
    @property
    def preparation(self)-> str|None:
        return self.__preparation

    @preparation.setter
    def preparation(self, value:str):
        allowed_preparations=(None, "gazpacho", "spanish_omelette", "broken_eggs_with_chorizo", "blended_mess", "cooked_mess")
        if value not in allowed_preparations:
            raise ValueError("Invalid dish")
        self.__preparation=value


    #property to check if there's anything in the dish (ingredients or cooked outcome)
    @property 
    def dish_full(self)->bool:
        return len(self.ingredients)>0 or self.preparation is not None
            
    #methods to add and remove ingredients from the dish, as well as to empty it
    def add_ingredient(self, ingredient: Ingredient):
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Only objects from Ingredient can be added")
        elif self.preparation is not None:
            raise ValueError("Cannot add ingredient to a prepared dish")
        else:
            self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient: Ingredient):
        if ingredient in self.ingredients:
            self.ingredients.remove(ingredient)

    def draw(self):
        pyxel.blt(self.x, self.y, *self.image, 0)

    def empty_dish(self):
        self.ingredients=[]
        self.preparation=None
