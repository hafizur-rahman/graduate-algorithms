#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Sudoku solver using the python-constraint library.
Author: ChatGPT (OpenAI)
"""

from __future__ import annotations
from constraint import Problem, AllDifferentConstraint
import sys
from typing import List, Tuple

# ------------------------------------------------------------ #
# 1. Helper functions
# ------------------------------------------------------------ #

Grid = List[List[int]]   # 9x9, 0 = empty


def parse_puzzle(text: str) -> Grid:
    """
    Convert a multiline string into a 9×9 list.
    Empty cells may be written as '0', '.' or omitted.
    """
    grid: Grid = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        row = []
        for ch in line:
            if ch in '0.':
                row.append(0)
            elif ch.isdigit():
                row.append(int(ch))
            else:
                raise ValueError(f"Invalid character in puzzle: '{ch}'")
        if len(row) != 9:
            raise ValueError("Each row must contain exactly 9 numbers.")
        grid.append(row)
    if len(grid) != 9:
        raise ValueError("Puzzle must contain exactly 9 rows.")
    return grid


def print_grid(grid: Grid) -> None:
    """Pretty‑print a Sudoku grid."""
    for r, row in enumerate(grid):
        if r % 3 == 0 and r != 0:
            print("-" * 21)
        line = ""
        for c, val in enumerate(row):
            if c % 3 == 0 and c != 0:
                line += "| "
            line += (str(val) if val != 0 else ".") + " "
        print(line)
    print()


# ------------------------------------------------------------ #
# 2. CSP construction and solving
# ------------------------------------------------------------ #

def build_sudoku_problem(grid: Grid) -> Problem:
    """
    Translate a 9×9 grid into a `Problem` instance.
    Pre‑filled cells are encoded as fixed values.
    """
    problem = Problem()
    digits = range(1, 10)

    # --- Variables: 81 cells ---------------------------------
    for r in range(9):
        for c in range(9):
            var_name = f"R{r}C{c}"
            # If the cell already contains a digit, restrict its domain to that digit
            if grid[r][c] != 0:
                problem.addVariable(var_name, [grid[r][c]])
            else:
                problem.addVariable(var_name, digits)

    # --- Row constraints ---------------------------------------
    for r in range(9):
        row_vars = [f"R{r}C{c}" for c in range(9)]
        problem.addConstraint(AllDifferentConstraint(), row_vars)

    # --- Column constraints ------------------------------------
    for c in range(9):
        col_vars = [f"R{r}C{c}" for r in range(9)]
        problem.addConstraint(AllDifferentConstraint(), col_vars)

    # --- 3×3 block constraints --------------------------------
    for br in range(3):
        for bc in range(3):
            block_vars = []
            for r in range(br * 3, br * 3 + 3):
                for c in range(bc * 3, bc * 3 + 3):
                    block_vars.append(f"R{r}C{c}")
            problem.addConstraint(AllDifferentConstraint(), block_vars)

    return problem


def solve_sudoku(grid: Grid) -> Grid | None:
    """
    Solve the Sudoku puzzle.
    Returns a solved 9×9 grid or None if no solution exists.
    """
    problem = build_sudoku_problem(grid)
    # Get *one* solution.  If you need all solutions, use problem.getSolutions()
    solution = problem.getSolution()
    if solution is None:
        return None

    # Convert the flat dict back into a 9×9 list
    solved_grid: Grid = [[0] * 9 for _ in range(9)]
    for key, val in solution.items():
        # key is like "R3C4"
        r = int(key[1])
        c = int(key[3])
        solved_grid[r][c] = val
    return solved_grid


# ------------------------------------------------------------ #
# 3. Demo / command‑line usage
# ------------------------------------------------------------ #

if __name__ == "__main__":
    demo_puzzle = """
    530070000
    600195000
    098000060
    800060003
    400803001
    700020006
    060000280
    000419005
    000080079
    """

    try:
        puzzle_grid = parse_puzzle(demo_puzzle)
    except ValueError as e:
        print(f"Error parsing puzzle: {e}", file=sys.stderr)
        sys.exit(1)

    print("Initial puzzle:")
    print_grid(puzzle_grid)

    solved = solve_sudoku(puzzle_grid)

    if solved is None:
        print("No solution exists for this puzzle.", file=sys.stderr)
    else:
        print("Solved puzzle:")
        print_grid(solved)
