#!/usr/bin/env python3
#  solve_twowwo_four.py
#  Alphametic:  TWO + TWO = FOUR
#
#  Requires:  pip install python-constraints

from constraint import Problem, AllDifferentConstraint

# ----- 1.  Problem definition --------------------------------------------
prob = Problem()

# Letters that appear in the puzzle
letters = ['T', 'W', 'O', 'F', 'U', 'R']

# All letters may take the values 0 … 9
prob.addVariables(letters, range(10))

# ----- 2.  Leading‑letter constraints --------------------------------------
#  T and F are the first digits of a number → they cannot be 0
prob.addConstraint(lambda t: t != 0, ['T'])
prob.addConstraint(lambda f: f != 0, ['F'])

# ----- 3.  All letters must be different ----------------------------------
prob.addConstraint(AllDifferentConstraint(), letters)

# ----- 4.  The core equation -----------------------------------------------
#  2 * (100*T + 10*W + O) == 1000*F + 100*O + 10*U + R
def alphametic_constraint(T, W, O, F, U, R):
    return 2 * (100 * T + 10 * W + O) == 1000 * F + 100 * O + 10 * U + R

prob.addConstraint(alphametic_constraint, letters)

# ----- 5.  Solve and print all solutions -----------------------------------
solutions = prob.getSolutions()

print(f"{len(solutions)} solution(s) found.\n")

for i, sol in enumerate(solutions, 1):
    # Pretty‑print the mapping
    mapping = {k: str(v) for k, v in sol.items()}
    two  = int(mapping['T'] + mapping['W'] + mapping['O'])
    four = int(mapping['F'] + mapping['O'] + mapping['U'] + mapping['R'])
    print(f"Solution {i}:")
    print(f"  TWO =  {two}")
    print(f"  FOUR= {four}")
    print(f"  {mapping}\n")
