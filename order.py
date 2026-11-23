# ⚠️ TODO block — quotes from the statement (v1.6) to guide you.
# Delete it and write your OWN comments before submitting (-0.25 if comments are missing).
# Write all the code yourselves: no AI in the code (statement, section 6).
#
# ORDER
# - Recipes ("an exact set of ingredients plus the equipment"; order does not matter):
#   - Gazpacho: chopped tomato + chopped onion -> blender. 10 points, 48 s, -5 if lost.
#   - Spanish omelette: chopped potato + chopped onion + egg -> pan. 12 points, 60 s, -6.
#   - Broken eggs with chorizo: chopped potato + egg + chopped chorizo -> pan. 12, 60 s, -6.
# - "The first order appears 3 seconds after the service starts."
# - "There will be at most 3 orders waiting at once. Each order is a gazpacho, a
#   Spanish omelette or broken eggs with chorizo, randomly selected."
# - "The first level has 4 orders and each new level has one more. They arrive
#   spread evenly over the service."
# - "Each ticket shows the icon of the finished dish, the ingredients and its time
#   counter." When the time runs out, the order is lost and a failure is added.
# - Penalty: -0.5 "if lists are not used to represent orders and ingredients".
# - Design question: is a recipe its own class? (yours to decide)
