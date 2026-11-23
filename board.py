# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# BOARD (the class that "has" the others, like Board in the drawing and moving
# examples: material/final-project/drawing-example/drawing_example/board.py)
# - In the examples it starts pyxel (init, load, run) and has update and draw.
# - Screen: 192 x 176. "The service board takes the top 192 x 32 pixels"; the
#   kitchen is below it.
# - Kitchen: "The kitchen is shown in Figure 1, with every element always in the
#   same place." "Keep the layout as data, in a list or a table the kitchen reads
#   when the game starts."
# - "A counter divides the kitchen into two zones." "Each zone has three rows of
#   floor and a worktop along its outer edge. Chefs can only stand on the floor."
# - Service board: orders on the left (one ticket each, with its time counter);
#   score, failures and timer on the right. "as long as all the orders fit at once."
# - "The service lasts 3 minutes and ends when the timer runs out or after 3
#   failures." "The score never goes below zero." After 3 failures: "Game over".
# - New level: "everything is cleaned up and a new service starts at the next
#   level. The score and the failures remain from one level to the next."
# - "Time is measured by counting frames. Pyxel runs at 30 frames per second."
# - Design question: one class for the kitchen and another for the service board,
#   or all here? (yours to decide; methods longer than one screen: -0.5)
