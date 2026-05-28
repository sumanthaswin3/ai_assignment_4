# Australia Map Coloring using CSP

**Name:** Sumanth Aswin  
**Roll Number:** SE24UCSE016  
**Course:** Artificial Intelligence  

---

## Objective

To solve the Australia Map Coloring problem using Constraint Satisfaction Problem (CSP) formulation.

---

## Problem Description

The map coloring problem involves assigning colors to regions of a map such that no two adjacent regions have the same color.

The seven principal states and territories considered are:

- WA
- NT
- Q
- SA
- NSW
- V
- T

---

## CSP Components

### Variables
The states and territories:
WA, NT, Q, SA, NSW, V, T

### Domains
Possible colors:
Red, Green, Blue

### Constraints
Adjacent states cannot have the same color.

---

## Method Used

This program uses **Backtracking Search** to assign colors to each state while checking consistency with neighboring states.

---

## File

- `australia_csp.py` — Python implementation
- `README.md` — Documentation

---

## Run

```bash
python3 australia_csp.py


Sample Output

WA -> Red
NT -> Green
Q -> Red
SA -> Blue
NSW -> Green
V -> Red
T -> Red

Conclusion

This program demonstrates how map coloring can be modeled and solved as a Constraint Satisfaction Problem using backtracking search.


