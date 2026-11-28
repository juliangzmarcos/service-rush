# Sprites — image bank 0

File: `assets/service-rush.pyxres`. All sprites are **16×16**, default Pyxel palette. **Colour 0 is transparent**, so draw them with `colkey=0`:

```python
pyxel.blt(x, y, 0, u, v, 16, 16, 0)
```

Each tuple is `(bank, u, v, w, h)`.

| Group | Sprite | Tuple |
|---|---|---|
| Chefs | chef 1: front | `(0, 0, 0, 16, 16)` |
|  | chef 1: side walk 1 | `(0, 16, 0, 16, 16)` |
|  | chef 1: side walk 2 | `(0, 32, 0, 16, 16)` |
|  | chef 1: carrying (arms up) | `(0, 48, 0, 16, 16)` |
|  | chef 1: front, rushed | `(0, 64, 0, 16, 16)` |
|  | chef 1: side walk 1, rushed | `(0, 80, 0, 16, 16)` |
|  | chef 1: side walk 2, rushed | `(0, 96, 0, 16, 16)` |
|  | chef 1: carrying (arms up), rushed | `(0, 112, 0, 16, 16)` |
|  | chef 2: front | `(0, 128, 0, 16, 16)` |
|  | chef 2: side walk 1 | `(0, 144, 0, 16, 16)` |
|  | chef 2: side walk 2 | `(0, 160, 0, 16, 16)` |
|  | chef 2: carrying (arms up) | `(0, 176, 0, 16, 16)` |
|  | chef 2: front, rushed | `(0, 192, 0, 16, 16)` |
|  | chef 2: side walk 1, rushed | `(0, 208, 0, 16, 16)` |
|  | chef 2: side walk 2, rushed | `(0, 224, 0, 16, 16)` |
|  | chef 2: carrying (arms up), rushed | `(0, 240, 0, 16, 16)` |
| Raw ingredients | tomato | `(0, 0, 16, 16, 16)` |
| | potato | `(0, 16, 16, 16, 16)` |
| | onion | `(0, 32, 16, 16, 16)` |
| | chorizo | `(0, 48, 16, 16, 16)` |
| | egg | `(0, 64, 16, 16, 16)` |
| Chopped | tomato | `(0, 0, 32, 16, 16)` |
| | potato | `(0, 16, 32, 16, 16)` |
| | onion | `(0, 32, 32, 16, 16)` |
| | chorizo | `(0, 48, 32, 16, 16)` |
| Dishes | empty | `(0, 0, 48, 16, 16)` |
| | gazpacho | `(0, 16, 48, 16, 16)` |
| | Spanish omelette | `(0, 32, 48, 16, 16)` |
| | broken eggs with chorizo | `(0, 48, 48, 16, 16)` |
| | blended mess (not a recipe) | `(0, 64, 48, 16, 16)` |
| | cooked mess (not a recipe) | `(0, 80, 48, 16, 16)` |
| Kitchen tiles (opaque) | floor | `(0, 0, 64, 16, 16)` |
| | worktop | `(0, 16, 64, 16, 16)` |
| | wall (dividing counter) | `(0, 32, 64, 16, 16)` |
| | hand-over surface | `(0, 48, 64, 16, 16)` |
| | drawer (the ingredient is drawn on top) | `(0, 64, 64, 16, 16)` |
| | chopping board | `(0, 80, 64, 16, 16)` |
| | blender | `(0, 96, 64, 16, 16)` |
| | pan | `(0, 112, 64, 16, 16)` |
| | dish stack | `(0, 128, 64, 16, 16)` |
| | delivery counter | `(0, 144, 64, 16, 16)` |
| | bin | `(0, 160, 64, 16, 16)` |
| | sink (Sprint 5) | `(0, 176, 64, 16, 16)` |
| Working equipment | blender full | `(0, 0, 80, 16, 16)` |
| | pan cooking | `(0, 16, 80, 16, 16)` |
| Service board | failure (X) | `(0, 32, 80, 16, 16)` |
| | clock | `(0, 48, 80, 16, 16)` |
| | star (Sprint 5) | `(0, 64, 80, 16, 16)` |

## Notes
- Side sprites face **right**. To face left, use a negative width: `pyxel.blt(x, y, 0, u, v, -16, 16, 0)`.
- Carrying a dish: draw the dish on top, about 10 px above the chef.
- "Rushed" = red face and a drop of sweat.
- A dish with loose ingredients has no sprite of its own: draw the empty dish and the ingredients on top.
- The graphics were generated with AI (Claude), with the teacher's permission (class of 9 Nov). Only the graphics: the game code is ours.
