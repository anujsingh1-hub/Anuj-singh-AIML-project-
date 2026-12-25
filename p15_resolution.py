# Prove Mortal(Socrates) from: Man(x) -> Mortal(x), Man(Socrates)
def is_var(t):
    return t[0].islower()

def unify(a, b):
    if a[0] != b[0] or len(a) != len(b):
        return None
    s = {}
    for x, y in zip(a[1:], b[1:]):
        x, y = s.get(x, x), s.get(y, y)
        if x == y:
            continue
        if is_var(x):
            s[x] = y
        elif is_var(y):
            s[y] = x
        else:
            return None
    return s

# literal = (sign, (predicate, args...)), clause = frozenset of literals
def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0]:
                s = unify(l1[1], l2[1])
                if s is not None:
                    rest = (c1 - {l1}) | (c2 - {l2})
                    yield frozenset((g, (p[0], *[s.get(t, t) for t in p[1:]])) for g, p in rest)

def prove(kb, goal):
    negated = frozenset({(not goal[0], goal[1])})
    clauses = set(kb) | {negated}
    while True:
        new = set()
        for a in clauses:
            for b in clauses:
                for r in resolve(a, b):
                    if not r:
                        return True
                    new.add(r)
        if new <= clauses:
            return False
        clauses |= new

kb = [
    frozenset({(False, ("Man", "x")), (True, ("Mortal", "x"))}),
    frozenset({(True, ("Man", "Socrates"))}),
]
print("Mortal(Socrates) proved:", prove(kb, (True, ("Mortal", "Socrates"))))
