#
# https://www.geeksforgeeks.org/artificial-intelligence/constraint-satisfaction-problems-csp-in-artificial-intelligence/
#
class CSP:
    def __init__(self, variables, domains, constraints):
        self.variables = variables
        self.domains = domains
        self.constraints = constraints
        self.solution = None

    #-------------------------------------------------------------------------------
    #   function BACKTRACKING-SEARCH(csp) returns solution/failure 
    #     return RECURSIVE-BACKTRACK({}, csp)
    #
    #   function RECURSIVE-BACKTRACK(assignment,csp) returns solution/failure
    #     if `assignment` is complete then return `assignment`
    #     `var` ← SELECT-UNASSIGNED-VARIABLE(VARIABLES[csp],assignment,csp)
    #     for each `value` in ORDER-DOMAIN-VALUES(var,assignment,csp) do
    #         if `value` is consistent with `assignment` given CONSTRAINTS[csp] then 
    #           add {`var` = `value`} to assignment 
    #           result ← RECURSIVE-BACKTRACK(assignment, csp) 
    #           
    #           if result != failure then return result
    #           
    #           remove {`var` = `value`} from assignment
    #     return failure
    #-------------------------------------------------------------------------------
    def solve(self):
        assignment = {}
        self.solution = self.backtrack(assignment)
        return self.solution

    def backtrack(self, assignment):
        if len(assignment) == len(self.variables):
            return assignment

        var = self.select_unassigned_variable(assignment)
        for value in self.order_domain_values(var, assignment):
            if self.is_consistent(var, value, assignment):
                assignment[var] = value
                result = self.backtrack(assignment)
                if result is not None:
                    return result
                del assignment[var]
        return None

    def select_unassigned_variable(self, assignment):
        unassigned_vars = [var for var in self.variables if var not in assignment]
        return min(unassigned_vars, key=lambda var: len(self.domains[var]))

    def order_domain_values(self, var, assignment):
        return self.domains[var]

    def is_consistent(self, var, value, assignment):
        for constraint_var in self.constraints[var]:
            if constraint_var in assignment and assignment[constraint_var] == value:
                return False
        return True

puzzle = [[5, 3, 0, 0, 7, 0, 0, 0, 0],
          [6, 0, 0, 1, 9, 5, 0, 0, 0],
          [0, 9, 8, 0, 0, 0, 0, 6, 0],
          [8, 0, 0, 0, 6, 0, 0, 0, 3],
          [4, 0, 0, 8, 0, 3, 0, 0, 1],
          [7, 0, 0, 0, 2, 0, 0, 0, 6],
          [0, 6, 0, 0, 0, 0, 2, 8, 0],
          [0, 0, 0, 4, 1, 9, 0, 0, 5],
          [0, 0, 0, 0, 8, 0, 0, 7, 9]]

def print_sudoku(puzzle):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - ")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")
            print(puzzle[i][j], end=" ")
        print()

print("Initial Sudoku Puzzle:\n")
print_sudoku(puzzle)

digits = range(1, 10)

rows = "ABCDEFGHI"
cols = digits

variables = [f"{rows[r]}{c+1}" for r in range(9) for c in range(9)]
#print(variables)

domains = {
    f"{rows[r]}{c+1}": {puzzle[r][c]} if puzzle[r][c] != 0 else set(range(1, 10)) for r in range(9) for c in range(9)
}

#print(domains)

constraints = {}
def add_constraint(var):
    constraints[var] = []

    for i in range(9):
        if rows[i] != var[0]:
            constraints[var].append(f"{rows[i]}{int(var[1])}")  
        
        if rows[i] != var[1]:
            constraints[var].append(f"{var[0]}{i+1}")  
    
    sub_i, sub_j = rows.index(var[0]) // 3, int(var[1]) // 3
    for i in range(sub_i * 3, (sub_i + 1) * 3):
        for j in range(sub_j * 3, (sub_j + 1) * 3):
            if f"{rows[i]}{var[1]}" != var:
                constraints[var].append(f"{rows[i]}{j+1}")  

for var in variables:
    add_constraint(var)

print(constraints)

csp = CSP(variables, domains, constraints)
sol = csp.solve()

# solution = [[0 for _ in range(9)] for _ in range(9)]
# for var, val in sol.items():
#     solution[rows.index(int(var[0]))][int(var[1])] = val

# print("\n******* Solution *******\n")
# print_sudoku(solution)