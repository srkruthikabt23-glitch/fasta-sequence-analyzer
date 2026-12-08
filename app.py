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

# Read the FASTA file
file_path = "data/sample.fasta"
sequence = read_fasta(file_path)
# Validate DNA sequence
is_valid, invalid_characters = validate_dna_sequence(sequence)

if not is_valid:
    print("ERROR: Invalid DNA sequence!")
    print("Invalid characters found:", invalid_characters)
    raise SystemExit

print("DNA sequence validation: PASSED")

# Calculate sequence properties
length = calculate_length(sequence)
gc_content = calculate_gc_content(sequence)
# Calculate nucleotide frequency
frequency = calculate_nucleotide_frequency(sequence)

print("\n===== NUCLEOTIDE FREQUENCY =====")

for nucleotide, values in frequency.items():
    print(
        nucleotide,
        "Count:", values["count"],
        "| Percentage:", values["percentage"], "%"
    )

# Display results
print("===== FASTA SEQUENCE ANALYSIS =====")
print("DNA Sequence:", sequence)
print("Sequence Length:", length)
print("GC Content:", round(gc_content, 2), "%")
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