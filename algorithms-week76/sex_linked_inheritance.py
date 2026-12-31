def male_disorder_probabilities(carrier_frequencies):
    return [freq / 2 for freq in carrier_frequencies]

carrier_frequencies = [0.1, 0.25, 0.5]

print(" ".join(f"{p:.3f}" for p in male_disorder_probabilities(carrier_frequencies)))
