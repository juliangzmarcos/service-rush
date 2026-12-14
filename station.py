from dish import Dish
from ingredient import Ingredient
class Station:
    """ A fixed place in the kitchen, that holds an item at a time.
    """
    def __init__(self): # Without parameters because all of them start empty.
        """Initialize the station as empty. 
        """
        self.__content = None

    @property
    def content(self):
        """ Returns what the station holds.
        """
        return self.__content

    @property 
    def is_empty(self):
        """ Returns true if the station holds nothing.
        """
        return self.__content is None

    def put(self, item):
        """ Puts an item, only if it is empty, otherwise raises a ValueErrorl
        """
        if self.is_empty:
            self.__content = item
        else:
            raise ValueError("The station is already full")

    def take(self):
        """ Takes out what the station holds, empties it and returns it.
        """
        item = self.__content
        self.__content = None
        return item

    def use(self, chef):
        """ The chef picks up the item, leaves the one he is carrying, or adds his dish's 
        ingredients to the dish on the station.
        """
        if chef.hands_free and not self.is_empty:
            chef.pick_up(self.take())
        elif not chef.hands_free and self.is_empty:
            self.put(chef.drop())
        elif not chef.hands_free and not self.is_empty and chef.holding.dish_full and chef.holding.preparation is None and self.content.preparation is None:
            for ingredient in chef.holding.ingredients:
                self.content.add_ingredient(ingredient)
            chef.holding.empty_dish()


class DishStack(Station):
    """ A stack of plates that never runs out
    """
    def use(self, chef):
        """ Gives the chef a new empty dish if his hands are free. Only chef 2 can take dishes.
        """
        if chef.hands_free and chef.number == 2:
            chef.pick_up(Dish())

class Drawer(Station):
    """ A drawer that gives one kind of ingredient and never runs out.
    """
    def __init__(self, ingredient: str):
        """Receive the ingredient provided by the drawer and store it.
        """
        super().__init__()
        self.__ingredient = ingredient

    def use(self, chef):
        """Adds the drawer's ingredient to the dish the chef is carrying.
        """
        if not chef.hands_free: # If the chef carries a plate
            chef.holding.add_ingredient(Ingredient(self.__ingredient))

class ChoppingBoard(Station):
    """ A chopping board that chops every ingredient that can be chopped.
    """
    def use(self, chef):
        """ A full dish leaves its ingredients on the board and they are chopped;
        an empty dish takes them back
        """
        if not chef.hands_free and chef.holding.dish_full and self.is_empty:
            ingredients = chef.holding.ingredients
            chef.holding.empty_dish()
            for ingredient in ingredients:
                ingredient.chop()
            self.put(ingredients)
        elif not chef.hands_free and not chef.holding.dish_full and not self.is_empty:
            for ingredient in self.take():
                chef.holding.add_ingredient(ingredient)
            
class Bin(Station):
    """Trash bin where the contents of a dish are discarded. 
    """
    def use(self, chef):
        """Empty the dish if the chef is holding a full one, holding a full one the plate keeps in the hand.
        """
        if not chef.hands_free and chef.holding.dish_full:
            chef.holding.empty_dish()

class Equipment(Station):
    """ A blender or a pan: it prepares what the chef puts in it.
    """
    def __init__(self, kind: str, recipes: dict):
        """Receive the equipment type (blender or pan) and the recipes, and store them.
        """
        super().__init__()
        self.__kind = kind
        self.__recipes = recipes

    def use(self, chef):
        """If the chef brings a full dish, the equipment prepares it; 
        with an empty dish, he takes it out
        """
        if not chef.hands_free and chef.holding.dish_full and self.is_empty:
            ingredients = chef.holding.ingredients
            chef.holding.empty_dish()
            dish = Dish()
            dish.ingredients = ingredients
            dish.prepare(self.__kind, self.__recipes)
            self.put(dish)
        elif not chef.hands_free and not chef.holding.dish_full and not self.is_empty:
            cooked = self.take()
            chef.holding.preparation = cooked.preparation

class Serve(Station):
    """ The delivery counter: the chef hands in the dish here
    """
    def __init__(self, service_board):
        """Receive the service_board and store it to deliver dishes to it.
        """
        super().__init__()
        self.__service_board = service_board

    def use(self, chef):
        """ If the chef brings a full dish, it is delivered and disappears. Only chef 1 can serve.
        """
        if not chef.hands_free and chef.holding.dish_full and chef.number == 1:
            self.__service_board.deliver_dish(chef.holding)
            chef.drop()