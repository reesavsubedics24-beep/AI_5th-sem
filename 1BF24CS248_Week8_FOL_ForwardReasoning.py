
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
                resolvents.append(frozenset(new_clause))

    return resolvents


def fol_resolution(KB):
    clauses = list(KB)

    while True:
        new = set()

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                c1 = clauses[i]
                c2 = clauses[j]

                resolvents = resolve(c1, c2)

                for r in resolvents:

                    if len(r) == 0:
                        print("\nEmpty clause obtained: {}")
                        print("Query is PROVED")
                        return True

                    if r not in clauses:
                        new.add(r)

        if not new:
            print("\nNo new clauses generated.")
            print("Query cannot be proved.")
            return False

        print("\nNew clauses generated:")

        for clause in new:
            print(" OR ".join(sorted(clause)))

        clauses.extend(new)


# Knowledge Base (CNF)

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

    frozenset(["Missile(T1)"]),

    # Country A is an enemy of America
    frozenset(["Enemy(A,America)"]),

    # Robert is an American
    frozenset(["American(Robert)"]),

    # Negation of the query
    frozenset(["~Criminal(Robert)"])
]


print("FOL RESOLUTION")

fol_resolution(KB)