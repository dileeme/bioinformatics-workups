def parse_fasta(text):
    sequences = {}
    order = []
    label = None
    for line in text.strip().splitlines():
        if line.startswith(">"):
            label = line[1:].strip()
            sequences[label] = ""
            order.append(label)
        else:
            sequences[label] += line.strip()
    return order, sequences

def pairwise_align(s, t, match=1, mismatch=-1, gap=-2):
    n, m = len(s), len(t)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = i * gap
    for j in range(1, m + 1):
        dp[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = dp[i - 1][j - 1] + (match if s[i - 1] == t[j - 1] else mismatch)
            up = dp[i - 1][j] + gap
            left = dp[i][j - 1] + gap
            dp[i][j] = max(diag, up, left)

    aligned_s, aligned_t = [], []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i - 1][j - 1] + (match if s[i - 1] == t[j - 1] else mismatch):
            aligned_s.append(s[i - 1])
            aligned_t.append(t[j - 1])
            i -= 1
            j -= 1
        elif i > 0 and dp[i][j] == dp[i - 1][j] + gap:
            aligned_s.append(s[i - 1])
            aligned_t.append("-")
            i -= 1
        else:
            aligned_s.append("-")
            aligned_t.append(t[j - 1])
            j -= 1
    return "".join(reversed(aligned_s)), "".join(reversed(aligned_t))

def column_score(column, residue, match=1, mismatch=-1, gap=-2):
    total = 0
    for c in column:
        if c == "-" or residue == "-":
            total += gap
        else:
            total += match if c == residue else mismatch
    return total

def add_to_profile(rows, seq, match=1, mismatch=-1, gap=-2):
    n = len(rows[0])
    k = len(rows)
    m = len(seq)
    columns = [[row[i] for row in rows] for i in range(n)]

    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = dp[i - 1][0] + column_score(columns[i - 1], "-", match, mismatch, gap)
    for j in range(1, m + 1):
        dp[0][j] = dp[0][j - 1] + gap * k
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diag = dp[i - 1][j - 1] + column_score(columns[i - 1], seq[j - 1], match, mismatch, gap)
            up = dp[i - 1][j] + column_score(columns[i - 1], "-", match, mismatch, gap)
            left = dp[i][j - 1] + gap * k
            dp[i][j] = max(diag, up, left)

    ops = []
    i, j = n, m
    while i > 0 and j > 0:
        diag = dp[i - 1][j - 1] + column_score(columns[i - 1], seq[j - 1], match, mismatch, gap)
        up = dp[i - 1][j] + column_score(columns[i - 1], "-", match, mismatch, gap)
        if dp[i][j] == diag:
            ops.append(("match", i - 1, j - 1))
            i -= 1
            j -= 1
        elif dp[i][j] == up:
            ops.append(("up", i - 1, None))
            i -= 1
        else:
            ops.append(("left", None, j - 1))
            j -= 1
    while i > 0:
        ops.append(("up", i - 1, None))
        i -= 1
    while j > 0:
        ops.append(("left", None, j - 1))
        j -= 1
    ops.reverse()

    new_rows = [[] for _ in range(k)]
    new_seq_row = []
    for op, ci, sj in ops:
        if op == "match":
            for r in range(k):
                new_rows[r].append(columns[ci][r])
            new_seq_row.append(seq[sj])
        elif op == "up":
            for r in range(k):
                new_rows[r].append(columns[ci][r])
            new_seq_row.append("-")
        else:
            for r in range(k):
                new_rows[r].append("-")
            new_seq_row.append(seq[sj])

    result_rows = ["".join(r) for r in new_rows]
    result_rows.append("".join(new_seq_row))
    return result_rows

def progressive_alignment(sequences, match=1, mismatch=-1, gap=-2):
    rows = list(pairwise_align(sequences[0], sequences[1], match, mismatch, gap))
    for seq in sequences[2:]:
        rows = add_to_profile(rows, seq, match, mismatch, gap)
    return rows

def most_different_label(labels, rows):
    n = len(rows)
    length = len(rows[0])
    total_diff = [0] * n
    for col in range(length):
        chars = [row[col] for row in rows]
        for i in range(n):
            for j in range(n):
                if i != j and chars[i] != chars[j]:
                    total_diff[i] += 1
    best = max(range(n), key=lambda i: total_diff[i])
    return labels[best]

fasta = """
>Rosalind_1
ATCCGGTTAACGTAGCATGC
>Rosalind_2
ATCCGGTTAACGTAGCATGA
>Rosalind_3
ATCCGCTTAACGTAGCATGC
>Rosalind_4
TTGGCCAAGGCTAGCATCGA
"""

labels, sequences = parse_fasta(fasta)
rows = progressive_alignment([sequences[label] for label in labels])

print(most_different_label(labels, rows))
