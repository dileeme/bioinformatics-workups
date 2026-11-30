def dominant_allele_frequency(recessive_genotype_freq):
    q = recessive_genotype_freq ** 0.5
    return 1 - q

def carrier_probability(recessive_genotype_freq):
    p = dominant_allele_frequency(recessive_genotype_freq)
    return 1 - p ** 2

frequencies = [0.1, 0.25, 0.5]

results = [carrier_probability(f) for f in frequencies]
print(" ".join(f"{r:.3f}" for r in results))
