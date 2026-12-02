# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# ORDER
# - Recipes ("an exact set of ingredients plus the equipment"; order does not matter):
#   - Gazpacho: chopped tomato + chopped onion -> blender. 10 points, 48 s, -5 if lost.
#   - Spanish omelette: chopped potato + chopped onion + egg -> pan. 12 points, 60 s, -6.
#   - Broken eggs with chorizo: chopped potato + egg + chopped chorizo -> pan. 12, 60 s, -6.
# - "The first order appears 3 seconds after the service starts."
# - "There will be at most 3 orders waiting at once. Each order is a gazpacho, a
#   Spanish omelette or broken eggs with chorizo, randomly selected."
# - "The first level has 4 orders and each new level has one more. They arrive
#   spread evenly over the service."
# - "Each ticket shows the icon of the finished dish, the ingredients and its time
#   counter." When the time runs out, the order is lost and a failure is added.
# - Penalty: -0.5 "if lists are not used to represent orders and ingredients".
# - Design question: is a recipe its own class? (yours to decide)


import json
with open("config.json", "r") as file:
    data = json.load(file)

RECIPES = data.get("recipes")

class Order:
    """This class represents a customer order"""
    def __init__(self, recipe_name: str):
        if recipe_name not in RECIPES:
            raise ValueError("This recipe does not exist")
        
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
