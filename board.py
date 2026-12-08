import pyxel
import json
from service_board import ServiceBoard
from chef import Chef


class Board:
    def __init__(self, config_path: str): 
        """ `config_path` receives the path of the config json from the object 
        created in main.py
        """
        with open(config_path, "r") as file:
            data = json.load(file)  # transforms .json text -> python
        self.__service_board = ServiceBoard(data["service"])
        self.__sprites = data["sprites"]
        self.__kitchen = data["kitchen"]
        self.__transparent_color = data["transparent_color"]
        self.__chef1 = Chef(*data["chef_positions"]["chef1"])
        self.__chef2 = Chef(*data["chef_positions"]["chef2"])
        pyxel.init(*data["board_size"], title="Service Rush",
                   fps=data["fps"], display_scale=4)
        pyxel.load("assets/service-rush.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

        if pyxel.btnp(pyxel.KEY_W):
            self.__chef1.move("up")
        elif pyxel.btnp(pyxel.KEY_S):
            self.__chef1.move("down")
        elif pyxel.btnp(pyxel.KEY_A):
            self.__chef1.move("left")
        elif pyxel.btnp(pyxel.KEY_D):
            self.__chef1.move("right")

        if pyxel.btnp(pyxel.KEY_UP):
            self.__chef2.move("up")
        elif pyxel.btnp(pyxel.KEY_DOWN):
            self.__chef2.move("down")
        elif pyxel.btnp(pyxel.KEY_LEFT):
            self.__chef2.move("left")
        elif pyxel.btnp(pyxel.KEY_RIGHT):
            self.__chef2.move("right")
        

    def draw(self):
        pyxel.cls(0)
        pyxel.rect(0, 0, 192, 32, 1)
        pyxel.blt(96, 8, *self.__sprites["service_board"]["star"], colkey = self.__transparent_color)
        pyxel.text(114, 13, str(self.__service_board.score), 7)
        pyxel.blt(128, 8, *self.__sprites["service_board"]["failure"], colkey = self.__transparent_color)
        pyxel.text(146, 13, str(self.__service_board.failures), 7)
        pyxel.blt(160, 8, *self.__sprites["service_board"]["clock"], colkey = self.__transparent_color)
        pyxel.text(178, 13, str(self.__service_board.time_left), 7)

        for row in range(len(self.__kitchen)):
            for col in range(len(self.__kitchen[row])): # row comes from the outer for: one row at a time
                tile = self.__kitchen[row][col]
                pyxel.blt((col * 16), (32 + row * 16), *self.__sprites["tiles"][tile])

        pyxel.blt(self.__chef1.x, self.__chef1.y, *self.__sprites["chef1"]["front"], colkey = self.__transparent_color)
        pyxel.blt(self.__chef2.x, self.__chef2.y, *self.__sprites["chef2"]["front"], colkey = self.__transparent_color)






