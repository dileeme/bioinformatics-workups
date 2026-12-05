def parse_masses(text):
    return [float(x) for x in text.strip().split()]

residue_mass = {
    "G": 57.02146, "A": 71.03711, "S": 87.03203, "P": 97.05276,
    "V": 99.06841, "T": 101.04768, "C": 103.00919, "I": 113.08406,
    "L": 113.08406, "N": 114.04293, "D": 115.02694, "Q": 128.05858,
    "K": 128.09496, "E": 129.04259, "M": 131.04049, "H": 137.05891,
    "F": 147.06841, "R": 156.10111, "Y": 163.06333, "W": 186.07931,
}

def infer_protein(masses):
    protein = []
    for i in range(len(masses) - 1):
        diff = masses[i + 1] - masses[i]
        amino_acid = min(residue_mass, key=lambda aa: abs(residue_mass[aa] - diff))
        protein.append(amino_acid)
    return "".join(protein)

masses_text = """
18.01056
204.08987
335.13036
463.18894
550.22097
"""

masses = parse_masses(masses_text)
print(infer_protein(masses))
