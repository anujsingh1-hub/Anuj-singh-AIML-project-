network = {("Tweety", "is_a", "Canary"), ("Canary", "is_a", "Bird"),
           ("Bird", "is_a", "Animal"), ("Bird", "has", "Wings"),
           ("Animal", "can", "Breathe")}

def forward_chain(facts):
    facts = set(facts)
    while True:
        # anything true of a parent is inherited by the child
        new = {(a, rel, obj) for a, r, b in facts if r == "is_a"
               for s, rel, obj in facts if s == b} - facts
        if not new:
            return facts
        facts |= new

for fact in sorted(forward_chain(network) - network):
    print("Inferred:", *fact)
