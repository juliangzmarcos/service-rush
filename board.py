import pyxel
import json
from service_board import ServiceBoard


class Board:
    def __init__(self, config_path: str): 
        """ `config_path` receives the path of the config json from the object 
        created in main.py
        """
        with open(config_path, "r") as file:
            data = json.load(file)  # transforms .json text -> python
        self.__service_board = ServiceBoard(data["service"])
        self.__sprites = data["sprites"]
        self.__chef_positions = data["chef_positions"]
        self.__kitchen = data["kitchen"]
        self.__transparent_color = data["transparent_color"]
        pyxel.init(*data["board_size"], title="Service Rush",
                   fps=data["fps"], display_scale=4)
        pyxel.load("assets/service-rush.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

    def draw(self):
        pyxel.cls(0)
        for row in range(len(self.__kitchen)):
            for col in range(len(self.__kitchen[row])): # row comes from the outer for: one row at a time
                tile = self.__kitchen[row][col]
                pyxel.blt((col * 16), (32 + row * 16), *self.__sprites["tiles"][tile])

        pyxel.blt(*self.__chef_positions["chef1"], *self.__sprites["chef1"]["front"], colkey = self.__transparent_color)
        pyxel.blt(*self.__chef_positions["chef2"], *self.__sprites["chef2"]["front"], colkey = self.__transparent_color)



