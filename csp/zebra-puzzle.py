#!/usr/bin/env python3
#  zebra-puzzle.py
#
# https://nalinc.github.io/aima-exercises/csp-exercises/ex_7/
#

from constraint import Problem, AllDifferentConstraint

# ------------------------------------------------------------------
# 1.  Problem instance
# ------------------------------------------------------------------
prob = Problem()

# ------------------------------------------------------------------
# 2.  Domains – 5 houses (positions 1 … 5)
# ------------------------------------------------------------------
houses = [1, 2, 3, 4, 5]

# ------------------------------------------------------------------
# 3.  Variables
#    (one per *value*; the value of the variable is the house number)
# ------------------------------------------------------------------
nationalities = ['Englishman', 'Spaniard', 'Norwegian', 'Ukrainian', 'Japanese']
colors = ['Red', 'Green', 'Ivory', 'Yellow', 'Blue']
candies = ['Hershey', 'Kit Kats', 'Smarties', 'Snickers', 'Milky Ways']
drinks = ['Orange Juice', 'Tea', 'Coffee', 'Milk', 'Water']
pets = ['Dog', 'Fox', 'Snails', 'Horse', 'Zebra']

for item in (nationalities + colors + candies + drinks + pets):
    prob.addVariable(item, houses)

# ------------------------------------------------------------------
# 4.  All‑Different constraints (one per attribute set)
# ------------------------------------------------------------------
for item in [nationalities, colors, candies, drinks, pets]:
    prob.addConstraint(AllDifferentConstraint(), item)

# ------------------------------------------------------------------
# 5.  Narrative constraints
# ------------------------------------------------------------------

# 1) The Englishman lives in the red house.
prob.addConstraint(lambda e, r: e == r, ("Englishman", "Red"))

# 2) The Spaniard owns the dog.
prob.addConstraint(lambda s, d: s == d, ("Spaniard", "Dog"))

# 3) The Norwegian lives in the first house on the left.
prob.addConstraint(lambda n: n == 1, ("Norwegian",))

# 4) The green house is immediately to the right of the ivory house.
prob.addConstraint(lambda g, i: g == i+1, ("Green", "Ivory"))

# 5) The man who eats Hershey bars lives in the house next to the man with the fox.
prob.addConstraint(lambda h, f: abs(h-f) == 1, ("Hershey", "Fox"))

# 6) Kit Kats are eaten in the yellow house.
prob.addConstraint(lambda k, y: k == y, ("Kit Kats", "Yellow"))

# 7) The Norwegian lives next to the blue house.
prob.addConstraint(lambda n, b: abs(n-b) == 1, ("Norwegian", "Blue"))

# 8) The Smarties eater owns snails.
prob.addConstraint(lambda sm, s: sm == s, ("Smarties", "Snails"))

# 9) The Snickers eater drinks orange juice.
prob.addConstraint(lambda s, o: s == o, ("Snickers", "Orange Juice"))

# 10) The Ukrainian drinks tea.
prob.addConstraint(lambda u, t: u == t, ("Ukrainian", "Tea"))

# 11) The Japanese eats Milky Ways.
prob.addConstraint(lambda j, m: j == m, ("Japanese", "Milky Ways"))

# 12) Kit Kats are eaten in a house next to the house where the horse is kept.
prob.addConstraint(lambda k, h: abs(k-h) == 1, ("Kit Kats", "Horse"))

# 13) Coffee is drunk in the green house.
prob.addConstraint(lambda c, g: c == g, ("Coffee", "Green"))

# 14) Milk is drunk in the middle house.
prob.addConstraint(lambda m: m == 3, ("Milk",))


# ------------------------------------------------------------------
# 6.  Solve
# ------------------------------------------------------------------
solutions = prob.getSolutions()

# There should be exactly one solution for a well‑posed puzzle
assert len(solutions) == 1, f"Expected 1 solution, got {len(solutions)}"

sol = solutions[0]

print("Solution found!")
print(f"  Zebra lives in house {sol['Zebra']}")
print(f"  Water is drunk in house {sol['Water']}")

grouped = {value: [key for key in sol if sol[key] == value] for value in set(sol.values())}

print(grouped)