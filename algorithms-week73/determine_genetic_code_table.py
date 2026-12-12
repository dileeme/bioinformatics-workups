STANDARD_CODE = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "UAU": "Y", "UAC": "Y", "UAA": "Stop", "UAG": "Stop",
    "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "UGU": "C", "UGC": "C", "UGA": "Stop", "UGG": "W",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

VERTEBRATE_MITOCHONDRIAL_CODE = dict(STANDARD_CODE)
VERTEBRATE_MITOCHONDRIAL_CODE["AGA"] = "Stop"
VERTEBRATE_MITOCHONDRIAL_CODE["AGG"] = "Stop"
VERTEBRATE_MITOCHONDRIAL_CODE["AUA"] = "M"
VERTEBRATE_MITOCHONDRIAL_CODE["UGA"] = "W"

GENETIC_CODES = {1: STANDARD_CODE, 2: VERTEBRATE_MITOCHONDRIAL_CODE}

def translate(dna, table):
    rna = dna.replace("T", "U")
    protein = []
    for i in range(0, len(rna) - 2, 3):
        amino_acid = table[rna[i:i + 3]]
        if amino_acid == "Stop":
            break
        protein.append(amino_acid)
    return "".join(protein)

def find_matching_code(dna, protein):
    for index, table in GENETIC_CODES.items():
        if translate(dna, table) == protein:
            return index
    return None

dna = "ATGTGAAGA"
protein = "MW"

print(find_matching_code(dna, protein))
