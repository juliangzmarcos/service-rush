import pyxel
import json
from service_board import ServiceBoard
from chef import Chef
from station import Station, DishStack, Drawer, ChoppingBoard, Bin, Equipment, Serve


class Board:
    """Manage the entire game; read config.json, create the kitchen, chefs, and stations, and open the window.
    """
    def __init__(self, config_path: str): 
        """ `config_path` receives the path of the config json from the object 
        created in main.py
        """
        with open(config_path, "r") as file:
            data = json.load(file)  # transforms .json text -> python
        self.__service_board = ServiceBoard(data["service"], data["recipes"], data["fps"]) #added data recipes and fps bc by changing the constructor of ServiceBoard, it now requires these two arguments as well
        self.__sprites = data["sprites"]
        self.__kitchen = data["kitchen"]
        self.__tile_size = data["tile_size"]
        self.__band_height = data["band_height"]
        self.__recipes = data["recipes"]
        self.__stations = {}
        self.__create_stations()
        self.__transparent_color = data["transparent_color"]
        self.__chef1 = Chef(*data["chef_positions"]["chef1"], 1, data["tile_size"])
        self.__chef2 = Chef(*data["chef_positions"]["chef2"], 2, data["tile_size"])
        pyxel.init(*data["board_size"], title="Service Rush",
                   fps=data["fps"], display_scale=4)
        pyxel.load("assets/service-rush.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self):
        """Update the service on each frame, stop the game if it has ended, and read the chefs' key inputs.
        """
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        self.__service_board.update()
        if self.__service_board.service_finished:
            if not self.__service_board.game_over and pyxel.btnp(pyxel.KEY_RETURN):
                self.__service_board.start_next_level()
            return
        if pyxel.btnp(pyxel.KEY_W):
            self.__move_chef(self.__chef1, "up")
        elif pyxel.btnp(pyxel.KEY_S):
            self.__move_chef(self.__chef1, "down")
        elif pyxel.btnp(pyxel.KEY_A):
            self.__move_chef(self.__chef1, "left")
        elif pyxel.btnp(pyxel.KEY_D):
            self.__move_chef(self.__chef1, "right")

        if pyxel.btnp(pyxel.KEY_UP):
            self.__move_chef(self.__chef2, "up")
        elif pyxel.btnp(pyxel.KEY_DOWN):
            self.__move_chef(self.__chef2, "down")
        elif pyxel.btnp(pyxel.KEY_LEFT):
            self.__move_chef(self.__chef2, "left")
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            self.__move_chef(self.__chef2, "right")

        if pyxel.btnp(pyxel.KEY_LSHIFT): # Action key: the chef uses the station in front of him.
            self.__use_station(self.__chef1)

        if pyxel.btnp(pyxel.KEY_RSHIFT): # Action key: the chef uses the station in front of him.
            self.__use_station(self.__chef2)
        
    def draw(self):
        """Draw each frame: the top bar, the kitchen, items on the stations, the chefs, and the end banner.
        """
        pyxel.cls(0)
        pyxel.rect(0, 0, 192, self.__band_height, 1)
        pyxel.blt(96, 8, *self.__sprites["service_board"]["star"], colkey = self.__transparent_color)
        pyxel.text(114, 13, str(self.__service_board.score), 7)
        pyxel.blt(128, 8, *self.__sprites["service_board"]["failure"], colkey = self.__transparent_color)
        pyxel.text(146, 13, str(self.__service_board.failures), 7)
        pyxel.blt(160, 8, *self.__sprites["service_board"]["clock"], colkey = self.__transparent_color)
        pyxel.text(178, 13, str(self.__service_board.time_left), 7)
        orders = self.__service_board.waiting_orders
        for i in range(len(orders)):
            order = orders[i]
            pyxel.blt(8 + i * 28, 4, *self.__sprites["dishes"][order.recipe_name], colkey = self.__transparent_color)
            pyxel.text(8 + i * 28, 22, str(order.time_left), 7)

        for row in range(len(self.__kitchen)):
            for col in range(len(self.__kitchen[row])): # row comes from the outer for: one row at a time
                tile = self.__kitchen[row][col]
                pyxel.blt((col * self.__tile_size), (self.__band_height + row * self.__tile_size), *self.__sprites["tiles"][tile])
                if tile in self.__sprites["ingredients"]["raw"]:
                    pyxel.blt((col * self.__tile_size), (self.__band_height + row * self.__tile_size), *self.__sprites["ingredients"]["raw"][tile], colkey= self.__transparent_color)

        for position in self.__stations:
            station = self.__stations[position]
            if not station.is_empty:
                if isinstance(station, ChoppingBoard):
                    for ingredient in station.content:
                        self.__draw_ingredient(ingredient, *position)
                else:
                    self.__draw_dish(station.content, *position)

        self.__draw_chef(self.__chef1, self.__sprites["chef1"])
        self.__draw_chef(self.__chef2, self.__sprites["chef2"])
        self.__draw_end_screen()

    def __is_floor(self, x: int, y: int):
        """ Private method because we won't use this method outside board. It returns whether the
        tile is floor or not (True/False)
        """            
        return self.__tile_at(x, y) == "floor"

    def __move_chef(self, chef, direction: str):
        """ Moves the chef in the given direction, but only if the next tile is floor
        """
        chef.turn(direction)
        if self.__is_floor(*chef.next_position(direction)) == True:
            chef.move(direction)

    def __tile_at(self, x: int, y: int):
        """ Returns the name of the tile at that position or "wall" if the position is outside
        the kitchen
        """
        col = x // self.__tile_size
        row = (y - self.__band_height) // self.__tile_size # Subtract the 32px top bar and divide by the tile size
        if col < 0 or col >= len(self.__kitchen[0]):
            return "wall"
        if row < 0 or row >= len(self.__kitchen):
            return "wall"
        return self.__kitchen[row][col]

    def __create_stations(self): # The dictionary key is the station's position in pixels
        """ Goes through the kitchen map and creates a station for every tile that is not floor
        or wall and saves it in the dictionary, with its position in pixels as the key.
        """
        for row in range(len(self.__kitchen)):
            for col in range(len(self.__kitchen[row])): # row comes from the outer for: one row at a time
                if self.__kitchen[row][col] != "floor" and self.__kitchen[row][col] != "wall":
                    if self.__kitchen[row][col] == "plates":
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = DishStack()
                    elif self.__kitchen[row][col] in self.__sprites["ingredients"]["raw"]:  
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = Drawer(self.__kitchen[row][col])
                    elif self.__kitchen[row][col] == "board":
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = ChoppingBoard()  
                    elif self.__kitchen[row][col] == "bin":
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = Bin()  
                    elif self.__kitchen[row][col] == "blender" or self.__kitchen[row][col] == "pan":
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = Equipment(self.__kitchen[row][col], self.__recipes)
                    elif self.__kitchen[row][col] == "serve":
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = Serve(self.__service_board)
                    else:
                        self.__stations[((col * self.__tile_size), (self.__band_height + row * self.__tile_size))] = Station()


    def __use_station(self, chef):
        """ if there is a station in front of the chef it calls its use method.
        """
        position = chef.facing_position()
        if position in self.__stations:
            self.__stations[position].use(chef)

    def __draw_chef(self, chef, sprites):
        """Draw the chef facing forward or carrying an item, placing the dish above their head if holding one.
        """
        if chef.hands_free:
            pyxel.blt(chef.x, chef.y, *sprites["front"], colkey = self.__transparent_color)
        else:
            pyxel.blt(chef.x, chef.y, *sprites["carry"], colkey = self.__transparent_color)
            self.__draw_dish(chef.holding, chef.x, chef.y - 10)

    def __draw_dish(self, dish, x, y):
        """Draw an empty dish or one with its preparation, with its ingredients on top.
        """
        if dish.preparation is None:
            pyxel.blt(x, y, *self.__sprites["dishes"]["empty"], colkey = self.__transparent_color)
        else:
            pyxel.blt(x, y, *self.__sprites["dishes"][dish.preparation], colkey = self.__transparent_color)
        for ingredient in dish.ingredients:
            self.__draw_ingredient(ingredient, x, y)

    def __draw_ingredient(self, ingredient, x, y):
        """ Draws one ingredient at (x,y), raw or chopped
        """
        pyxel.blt(x, y, *self.__sprites["ingredients"][ingredient.preparation][ingredient.name], colkey = self.__transparent_color)

    def __draw_end_screen(self):
        """Draw the end banner (GAME OVER or LEVEL COMPLETE) and the score when the service ends.
        """
        if not self.__service_board.service_finished:
            return 
        pyxel.rect(36, 68, 120, 50, 0)
        if self.__service_board.game_over:
            pyxel.text(78, 76, "GAME OVER", 8)
        else:
            pyxel.text(68, 76, "LEVEL COMPLETE", 11)
            pyxel.text(74, 96, "PRESS ENTER", 7)
        pyxel.text(74, 86, "SCORE " + str(self.__service_board.score), 7)









