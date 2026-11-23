# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# MAIN PROGRAM
# - "All the behaviour logic of each entity must be contained in its corresponding
#   class. Avoid including game logic in the main program (penalty if it occurs)."
# - "-0.5 points if there is code outside the classes (with the exception of the
#   main program)."
# - Look at material/final-project/drawing-example/drawing_example/main.py: it only
#   creates one object, and that object starts pyxel and runs the game.
# - Screen: 192 x 176 pixels. "To make the game look bigger, scale the whole screen
#   with display_scale in pyxel.init instead of scaling each image."
# - Sprites: assets/service-rush.pyxres (tuples in ../sprites.md).
#
# Design questions (yours to answer, see ../plan.md):
# - Which class "has" the others, like Board in the examples?
# - Where do the constants live? "All the values in this document (the position of
#   each element of the kitchen, times, points, penalties and the duration of the
#   service) are fixed. Define them as constants in the code."
# - "Keep the layout as data, in a list or a table the kitchen reads when the game
#   starts."
