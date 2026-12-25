def valid(on):
    """on = {block: what it rests on ('table' or another block)}"""
    supports = [s for s in on.values() if s != "table"]
    if len(supports) != len(set(supports)):
        return False  # two blocks on the same block
    for block in on:
        seen = set()
        while block != "table":
            if block in seen or block not in on:
                return False  # cycle or missing block
            seen.add(block)
            block = on[block]
    return True

def clear(on, block):
    return block not in on.values()

state = {"A": "table", "B": "A", "C": "B"}
print("Valid:", valid(state))
for b in state:
    print(f"{b}: on {state[b]}, clear={clear(state, b)}")
print("Cycle state valid:", valid({"A": "B", "B": "A"}))
