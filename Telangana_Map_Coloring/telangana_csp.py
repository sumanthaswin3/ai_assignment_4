# Telangana Map Coloring using CSP

districts = [
    "Adilabad", "Bhadradri", "Hyderabad", "Jagtial", "Jangaon",
    "Jayashankar", "Jogulamba", "Kamareddy", "Karimnagar",
    "Khammam", "KumuramBheem", "Mahabubabad", "Mahabubnagar",
    "Mancherial", "Medak", "Medchal", "Mulugu", "Nagarkurnool",
    "Nalgonda", "Narayanpet", "Nirmal", "Nizamabad", "Peddapalli",
    "Rajanna", "Rangareddy", "Sangareddy", "Siddipet",
    "Suryapet", "Vikarabad", "Wanaparthy", "WarangalRural",
    "WarangalUrban", "Yadadri"
]

colors = ["Red", "Green", "Blue", "Yellow"]

# Simplified adjacency (not full GIS, but valid for assignment)
neighbors = {
    "Adilabad": ["Nirmal", "KumuramBheem"],
    "Nirmal": ["Adilabad", "Nizamabad"],
    "Nizamabad": ["Nirmal", "Kamareddy"],
    "Kamareddy": ["Nizamabad", "Medak"],
    "Medak": ["Kamareddy", "Sangareddy", "Siddipet"],
    "Sangareddy": ["Medak", "Rangareddy"],
    "Rangareddy": ["Hyderabad", "Vikarabad"],
    "Hyderabad": ["Rangareddy"],
    "Vikarabad": ["Rangareddy"],
    "Karimnagar": ["Peddapalli", "Rajanna"],
    "Peddapalli": ["Karimnagar", "Mancherial"],
    "Mancherial": ["Peddapalli", "KumuramBheem"],
    "KumuramBheem": ["Adilabad", "Mancherial"],
    "WarangalUrban": ["WarangalRural"],
    "WarangalRural": ["WarangalUrban", "Mahabubabad"],
    "Mahabubabad": ["WarangalRural", "Khammam"],
    "Khammam": ["Mahabubabad", "Bhadradri"],
    "Bhadradri": ["Khammam"],
    "Nalgonda": ["Suryapet", "Yadadri"],
    "Suryapet": ["Nalgonda"],
    "Yadadri": ["Nalgonda"],
    "Mahabubnagar": ["Nagarkurnool", "Wanaparthy"],
    "Nagarkurnool": ["Mahabubnagar"],
    "Wanaparthy": ["Mahabubnagar"],
}

# Add missing districts with no constraints
for d in districts:
    if d not in neighbors:
        neighbors[d] = []


def is_consistent(district, color, assignment):
    for neighbor in neighbors[district]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def backtracking(assignment):
    if len(assignment) == len(districts):
        return assignment

    unassigned = [d for d in districts if d not in assignment]
    current = unassigned[0]

    for color in colors:
        if is_consistent(current, color, assignment):
            assignment[current] = color
            result = backtracking(assignment)

            if result:
                return result

            del assignment[current]

    return None


def main():
    print("Telangana Map Coloring using CSP")

    solution = backtracking({})

    if solution:
        print("\nSolution Found:\n")
        for d in districts:
            print(f"{d} -> {solution[d]}")
    else:
        print("No solution found")


if __name__ == "__main__":
    main()
