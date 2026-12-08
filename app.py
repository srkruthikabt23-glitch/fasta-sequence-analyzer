import argparse

from src.analyzer import (
    read_fasta,
    calculate_length,
    calculate_gc_content,
    calculate_nucleotide_frequency,
    transcribe_dna_to_rna,
    reverse_complement,
    translate_dna,
    validate_dna_sequence
)


# Accept FASTA file path from command line
parser = argparse.ArgumentParser(
    description="Advanced FASTA Sequence Analyzer"
)

parser.add_argument(
    "fasta_file",
    nargs="?",
    default="data/sample.fasta",
    help="Path to the input FASTA file"
)

args = parser.parse_args()
file_path = args.fasta_file


# Read FASTA file
try:
    sequences = read_fasta(file_path)

except FileNotFoundError:
    print("ERROR: FASTA file not found:", file_path)
    raise SystemExit(1)


if not sequences:
    print("ERROR: No DNA sequences found in the FASTA file.")
    raise SystemExit(1)


print("\n======================================")
print("       ADVANCED FASTA ANALYZER")
print("======================================")

print("Input File:", file_path)
print("Total Sequences:", len(sequences))


# Analyse each FASTA sequence separately
for index, (header, sequence) in enumerate(sequences, start=1):

    print("\n\n======================================")
    print(f"           SEQUENCE {index}")
    print("======================================")

    print("Sequence ID:", header)

    # Validate DNA sequence
    is_valid, invalid_characters = validate_dna_sequence(sequence)

    if not sequence:
        print("ERROR: Empty DNA sequence. Skipping analysis.")
        continue

    if not is_valid:
        print("ERROR: Invalid DNA sequence!")
        print("Invalid characters found:", invalid_characters)
        print("Skipping this sequence.")
        continue

    print("DNA Sequence Validation: PASSED")

    # Calculate sequence properties
    length = calculate_length(sequence)
    gc_content = calculate_gc_content(sequence)
    frequency = calculate_nucleotide_frequency(sequence)

    # Display sequence analysis
    print("\n===== SEQUENCE ANALYSIS =====")
    print("DNA Sequence:", sequence)
    print("Sequence Length:", length)
    print("GC Content:", round(gc_content, 2), "%")

    # Display nucleotide frequency
    print("\n===== NUCLEOTIDE FREQUENCY =====")

    for nucleotide, values in frequency.items():
        print(
            nucleotide,
            "Count:", values["count"],
            "| Percentage:", values["percentage"], "%"
        )

    # DNA to RNA transcription
    rna_sequence = transcribe_dna_to_rna(sequence)

    print("\n===== DNA TO RNA TRANSCRIPTION =====")
    print("RNA Sequence:", rna_sequence)

    # Calculate reverse complement
    reverse_sequence = reverse_complement(sequence)

    print("\n===== REVERSE COMPLEMENT =====")
    print("Original DNA:", sequence)
    print("Reverse Complement:", reverse_sequence)

    # DNA to protein translation
    protein_sequence = translate_dna(sequence)

    print("\n===== DNA TO PROTEIN TRANSLATION =====")
    print("Protein Sequence:", protein_sequence)


print("\n======================================")
print("       ANALYSIS COMPLETED")
print("======================================")