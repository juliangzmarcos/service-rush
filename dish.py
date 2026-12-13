from ingredient import Ingredient

class Dish:
    """This class represents a dish and manages its ingredients and preparation state."""
    def __init__(self):
        """Initializes an empty dish with no ingredients or preparation"""
        self.ingredients=[]
        self.preparation=None

    @property
    def ingredients(self)->list:
        """returns the list of ingredients currently in the dish"""
        return self.__ingredients

    @ingredients.setter
    def ingredients(self, value:list):
            """Sets the ingredients after checking that the value is a list of Ingredient objects"""
            if not isinstance(value, list):
                raise TypeError("The ingredients must be a list")
            
            for ingredient in value:
                if not isinstance(ingredient, Ingredient):
                    raise TypeError("The list must contain objects in the Ingredient class")
                
            self.__ingredients = value

    @property
    def preparation(self)-> str:
        """Returns the current preparation or final recipe of the dish"""
        return self.__preparation

    @preparation.setter
    def preparation(self, value:str):
        """sets the preparation state after checking that it is valid"""
        allowed_preparations=(None, "gazpacho", "spanish_omelette", "broken_eggs_with_chorizo", "blended_mess", "cooked_mess")
        if value not in allowed_preparations:
            raise ValueError("Invalid dish")
        self.__preparation=value

    @property 
    def dish_full(self)->bool:
        """Checks if there's anything in the dish (ingredients or cooked outcome)."""
        return len(self.ingredients)>0 or self.preparation is not None
            
    def add_ingredient(self, ingredient: Ingredient):
        """Adds an ingredient to the dish if it has not already been prepared"""
        if not isinstance(ingredient, Ingredient):
            raise TypeError("Only objects from Ingredient can be added")
        elif self.preparation is not None:
            raise ValueError("Cannot add ingredient to a prepared dish")
        else:
            self.ingredients.append(ingredient)

    def remove_ingredient(self, ingredient: Ingredient):
        """removes an ingredient from the dish if it is present."""
        if ingredient in self.ingredients:
            self.ingredients.remove(ingredient)

    def empty_dish(self):
        """Removes all ingredients and resets the preparation state of the dish"""
        self.ingredients=[]
        self.preparation=None

    def prepare(self, equipment, recipes):
        """Checks the ingredients and equipment to determine the resulting dish"""
        #Convert the Ingredient objects into name and preparation pairs for comparison
        ingredients = []

        for ingredient in self.ingredients:
            ingredients.append((ingredient.name, ingredient.preparation))

        #check each recipe to find one that uses the selected equipment
        for recipe_name in recipes:
            recipe = recipes[recipe_name]

            if recipe["equipment"] == equipment:
                recipe_ingredients = []
                #Convert the recipe ingredients into tuples for comparison
                for item in recipe["ingredients"]:
                    recipe_ingredients.append(tuple(item))

                #Compare sorted lists so the order of ingredients does not matter
                if sorted(ingredients) == sorted(recipe_ingredients):
                    self.preparation = recipe_name
                    self.ingredients = []
                    return
                
        #if no recipe matches, the equipment produces the corresponding mess
        if equipment == "blender":
            self.preparation = "blended_mess"
        elif equipment == "pan":
            self.preparation = "cooked_mess"

        self.ingredients = []
