def to_split(row):
    return frozenset(i for i, bit in enumerate(row) if bit == "1")

def compatible(a, b, universe):
    not_a = universe - a
    not_b = universe - b
    quadrants = [a & b, a & not_b, not_a & b, not_a & not_b]
    return any(len(q) == 0 for q in quadrants)

def find_inconsistent_character(rows):
    universe = frozenset(range(len(rows[0])))
    splits = [to_split(row) for row in rows]
    for i, a in enumerate(splits):
        conflicts = 0
        for j, b in enumerate(splits):
            if i != j and not compatible(a, b, universe):
                conflicts += 1
        if conflicts > 0:
            return i
    return -1

rows = [
    "11100",
    "11000",
    "00011",
    "10100",
]

index = find_inconsistent_character(rows)
print(index + 1)
