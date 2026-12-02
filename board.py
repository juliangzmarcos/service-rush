import pyxel


class Board:
    def __init__(self):
        pyxel.init(192, 176, title="Service Rush", fps=30, display_scale=4)
        pyxel.load("assets/service-rush.pyxres")
        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btn(pyxel.KEY_Q):
            pyxel.quit()

    def draw(self):
        pyxel.cls(0)

