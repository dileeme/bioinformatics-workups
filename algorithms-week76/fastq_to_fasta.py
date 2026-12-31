def parse_fastq(text):
    lines = text.strip().splitlines()
    records = []
    for i in range(0, len(lines), 4):
        header = lines[i][1:].split()[0]
        seq = lines[i + 1]
        records.append((header, seq))
    return records

fastq = """
@Rosalind_0041 test
GGGCAACTGAATCACCTGTTGCAGCGGACAATTGCCTGAGTTGCAGTATGAGACGCTGC
+
%)*&#*)*"&%+!#+(,-)%).')+%&%+,#%&*).
@Rosalind_0040 test
AAAAATCAACATCATTTATACTGTGGCCCACCATGGCACTCTGTTTAGCTCCACACAGT
+
'*'(**)*!(!%&&*)!$,)+%.,)-%.!(((&+%
@Rosalind_0036 test
CAAGATCGGGCTATTGAGGACTCTGTTACAGCACACTGCTGCCTGACAAGAACTGAGAG
+
%')('+!&))+,)-%*+(+!.))'(,,$(%++%*%
"""

for header, seq in parse_fastq(fastq):
    print(">" + header)
    print(seq)
