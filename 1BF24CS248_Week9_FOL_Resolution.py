
def complement(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


def resolve(c1, c2):
    resolvents = []

    for literal in c1:
        opposite = complement(literal)

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})

            if not any(complement(x) in new_clause for x in new_clause):
                resolvents.append((frozenset(new_clause), literal))

    return resolvents


def display_clause(clause):
    if len(clause) == 0:
        return "{}"

    return " OR ".join(sorted(clause))


def show_tree(clause, proof, level=0):
    print("    " * level + display_clause(clause))

    if clause in proof:
        c1, c2, pivot = proof[clause]

        print("    " * (level + 1) + "Resolving on:", pivot)

        show_tree(c1, proof, level + 1)
        show_tree(c2, proof, level + 1)


def fol_resolution(KB, query):

    clauses = list(KB)

    support = [frozenset([complement(query)])]

    clauses.append(support[0])

    proof = {}
    generated = set(clauses)

    print("INITIAL CLAUSES:")

    for i, clause in enumerate(clauses):
        print("C" + str(i + 1) + ":", display_clause(clause))

    count = len(clauses)

    while support:

        current = support.pop(0)

        for clause in list(clauses):

            if current == clause:
                continue

            resolvents = resolve(current, clause)

            for resolvent, pivot in resolvents:

                if resolvent not in generated:

                    generated.add(resolvent)
                    clauses.append(resolvent)

                    count += 1

                    print("\nC" + str(count) + ":",
                          display_clause(resolvent))

                    print("Obtained from:",
                          display_clause(current),
                          "and",
                          display_clause(clause))

                    proof[resolvent] = (current, clause, pivot)

                    if len(resolvent) == 0:

                        print("\nEMPTY CLAUSE OBTAINED: {}")
                        print("QUERY IS PROVED")

                        print("\nRESOLUTION PROOF TREE:")
                        show_tree(resolvent, proof)

                        return True

                    support.append(resolvent)

    print("\nNo new clauses generated.")
    print("QUERY CANNOT BE PROVED")

    return False


# FOL REPRESENTATION

# American(Robert)
# Enemy(A, America)
# Owns(A, T1)
# Missile(T1)
# Missile(x) -> Weapon(x)
# Missile(x) AND Owns(A,x) -> Sells(Robert,x,A)
# Enemy(x,America) -> Hostile(x)
# American(p) AND Weapon(q) AND Sells(p,q,r)
# AND Hostile(r) -> Criminal(p)


# KNOWLEDGE BASE IN CNF

KB = [

    # Crime rule
    frozenset(["~American(Robert)", "~Weapon(T1)",
               "~Sells(Robert,T1,A)", "~Hostile(A)",
               "Criminal(Robert)"]),

    # Robert sold missiles to Country A
    frozenset(["~Missile(T1)", "~Owns(A,T1)",
               "Sells(Robert,T1,A)"]),

    # Missiles are weapons
    frozenset(["~Missile(T1)", "Weapon(T1)"]),

    # Enemy nations are hostile
    frozenset(["~Enemy(A,America)", "Hostile(A)"]),

    # Country A owns a missile
    frozenset(["Owns(A,T1)"]),

    # T1 is a missile
    frozenset(["Missile(T1)"]),

    # Country A is an enemy of America
    frozenset(["Enemy(A,America)"]),

    # Robert is an American
    frozenset(["American(Robert)"])
]


# QUERY

query = "Criminal(Robert)"


print("FIRST ORDER LOGIC - RESOLUTION\n")

fol_resolution(KB, query)
