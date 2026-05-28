# Australia Map Coloring using CSP

states = ['WA', 'NT', 'Q', 'SA', 'NSW', 'V', 'T']

colors = ['Red', 'Green', 'Blue']

neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'Q': ['NT', 'SA', 'NSW'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'NSW': ['Q', 'SA', 'V'],
    'V': ['SA', 'NSW'],
    'T': []
}


def is_consistent(state, color, assignment):
    for neighbor in neighbors[state]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtracking(assignment):
    if len(assignment) == len(states):
        return assignment

    unassigned = [state for state in states if state not in assignment]
    first = unassigned[0]

    for color in colors:
        if is_consistent(first, color, assignment):
            assignment[first] = color
            result = backtracking(assignment)
            if result is not None:
                return result
            del assignment[first]

    return None


def main():
    print("Australia Map Coloring using CSP")
    solution = backtracking({})

    if solution:
        print("\nSolution Found:")
        for state in states:
            print(f"{state} -> {solution[state]}")
    else:
        print("No solution found.")


if __name__ == "__main__":
    main()
