def read_fasta(file_path):
    """Read a FASTA file and return multiple DNA sequences with their headers."""

    sequences = []
    header = None
    sequence_parts = []

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):

                if header is not None:
                    sequences.append((header, "".join(sequence_parts)))

                header = line[1:].strip()
                sequence_parts = []

            else:
                if header is None:
                    header = "Sequence_1"

                sequence_parts.append(line.upper())

    if header is not None:
        sequences.append((header, "".join(sequence_parts)))

    return sequences

def calculate_length(sequence):
    """Calculate the total length of a DNA sequence."""

    return len(sequence)


def calculate_gc_content(sequence):
    """Calculate the GC percentage of a DNA sequence."""

    if len(sequence) == 0:
        return 0

    gc_count = sequence.count("G") + sequence.count("C")

    return (gc_count / len(sequence)) * 100
def calculate_nucleotide_frequency(sequence):
    """Calculate the count and percentage of each nucleotide."""

    nucleotides = ["A", "T", "G", "C"]

    frequency = {}

    for nucleotide in nucleotides:
        count = sequence.count(nucleotide)

        if len(sequence) > 0:
            percentage = (count / len(sequence)) * 100
        else:
            percentage = 0

        frequency[nucleotide] = {
            "count": count,
            "percentage": round(percentage, 2)
        }

    return frequency
def transcribe_dna_to_rna(sequence):
    """Convert a DNA sequence into an RNA sequence."""

    rna_sequence = sequence.replace("T", "U")

    return rna_sequence
def reverse_complement(sequence):
    """Generate the reverse complement of a DNA sequence."""

    complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G"
    }

    complementary_sequence = ""

    for nucleotide in sequence:
        complementary_sequence += complement[nucleotide]

    reverse_complement_sequence = complementary_sequence[::-1]

    return reverse_complement_sequence
def translate_dna(sequence):
    """Translate a DNA sequence into an amino acid sequence."""

    codon_table = {
        "TTT": "F", "TTC": "F",
        "TTA": "L", "TTG": "L",
        "CTT": "L", "CTC": "L",
        "CTA": "L", "CTG": "L",
        "ATT": "I", "ATC": "I",
        "ATA": "I", "ATG": "M",
        "GTT": "V", "GTC": "V",
        "GTA": "V", "GTG": "V",
        "TCT": "S", "TCC": "S",
        "TCA": "S", "TCG": "S",
        "AGT": "S", "AGC": "S",
        "CCT": "P", "CCC": "P",
        "CCA": "P", "CCG": "P",
        "ACT": "T", "ACC": "T",
        "ACA": "T", "ACG": "T",
        "GCT": "A", "GCC": "A",
        "GCA": "A", "GCG": "A",
        "TAT": "Y", "TAC": "Y",
        "TAA": "*", "TAG": "*",
        "CAT": "H", "CAC": "H",
        "CAA": "Q", "CAG": "Q",
        "AAT": "N", "AAC": "N",
        "AAA": "K", "AAG": "K",
        "GAT": "D", "GAC": "D",
        "GAA": "E", "GAG": "E",
        "TGT": "C", "TGC": "C",
        "TGA": "*", "TGG": "W",
        "CGT": "R", "CGC": "R",
        "CGA": "R", "CGG": "R",
        "AGA": "R", "AGG": "R",
        "GGT": "G", "GGC": "G",
        "GGA": "G", "GGG": "G"
    }

    protein = ""

    for i in range(0, len(sequence) - 2, 3):
        codon = sequence[i:i+3]
        amino_acid = codon_table.get(codon, "X")
        protein += amino_acid

    return protein
def validate_dna_sequence(sequence):
    """Check whether a DNA sequence contains only valid nucleotides."""

    valid_nucleotides = {"A", "T", "G", "C"}

    sequence = sequence.upper()

    invalid_characters = set(sequence) - valid_nucleotides

    if invalid_characters:
        return False, invalid_characters

    return True, set()