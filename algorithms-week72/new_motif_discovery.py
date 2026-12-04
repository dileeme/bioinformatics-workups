def consensus(windows):
    length = len(windows[0])
    result = []
    for i in range(length):
        column = [w[i] for w in windows]
        result.append(max(set(column), key=column.count))
    return result

def total_matches(windows):
    cons = consensus(windows)
    return sum(1 for w in windows for a, b in zip(w, cons) if a == b)

def best_window(sequence, length, cons):
    best_seq, best_dist = None, None
    for start in range(len(sequence) - length + 1):
        candidate = sequence[start:start + length]
        dist = sum(1 for a, b in zip(candidate, cons) if a != b)
        if best_dist is None or dist < best_dist:
            best_dist, best_seq = dist, candidate
    return best_seq

def discover_motif(sequences, length):
    best_score, best_windows = -1, None
    first = sequences[0]
    for start in range(len(first) - length + 1):
        windows = [first[start:start + length]]
        for sequence in sequences[1:]:
            windows.append(best_window(sequence, length, consensus(windows)))
        score = total_matches(windows)
        if score > best_score:
            best_score, best_windows = score, windows
    return best_windows

def windows_to_regex(windows):
    length = len(windows[0])
    parts = []
    for i in range(length):
        letters = sorted(set(w[i] for w in windows))
        parts.append(letters[0] if len(letters) == 1 else "[" + "".join(letters) + "]")
    return "".join(parts)

motif = "LVAGPSTNDEQKRHFYWCMI"
variant_a = motif[:3] + "S" + motif[4:12] + "R" + motif[13:]
variant_b = motif[:3] + "G" + motif[4:12] + "K" + motif[13:]
variant_c = motif[:3] + "S" + motif[4:12] + "K" + motif[13:]

sequences = [
    "MQKTWYAC" + motif + "PLLSSGGQ",
    "EEDDNNKK" + variant_a + "MQKTWYAC",
    "PLLSSGGQ" + variant_b + "FFYYWWCC",
    "RRHHIIVV" + variant_a + "EEDDNNKK",
    "FFYYWWCC" + variant_c + "RRHHIIVV",
]

windows = discover_motif(sequences, 20)
print(windows_to_regex(windows))
