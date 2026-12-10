from ingredient import Ingredient

class Dish:
    def __init__(self):
        self.ingredients=[]
        self.preparation=None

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
    def preparation(self)-> str:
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

    def empty_dish(self):
        self.ingredients=[]
        self.preparation=None

    def prepare(self, equipment, recipes):
        ingredients = []

        for ingredient in self.ingredients:
            ingredients.append((ingredient.name, ingredient.preparation))

        for recipe_name in recipes:
            recipe = recipes[recipe_name]

            if recipe["equipment"] == equipment:
                recipe_ingredients = []

                for item in recipe["ingredients"]:
                    recipe_ingredients.append(tuple(item))

                if sorted(ingredients) == sorted(recipe_ingredients):
                    self.preparation = recipe_name
                    self.ingredients = []
                    return

        if equipment == "blender":
            self.preparation = "blended_mess"
        elif equipment == "pan":
            self.preparation = "cooked_mess"

        self.ingredients = []
