# Advanced FASTA Sequence Analyzer

A Python-based bioinformatics tool for analysing DNA sequences stored in FASTA format. The application supports multiple sequences, performs nucleotide composition analysis, and generates biological sequence transformations.

## Project Overview

The Advanced FASTA Sequence Analyzer is a command-line bioinformatics application developed using Python.

It reads DNA sequences from FASTA files, identifies individual sequence records, validates nucleotide characters, and calculates important sequence properties.

The tool is designed to demonstrate the practical application of Python programming in basic bioinformatics workflows.

## Features

- **FASTA File Reading:** Reads DNA sequences from FASTA-formatted files.
- **Multiple Sequence Analysis:** Processes multiple FASTA records independently within a single file.
- **Sequence Identification:** Extracts and displays individual FASTA headers.
- **DNA Sequence Validation:** Identifies invalid nucleotide characters and skips invalid sequences.
- **Sequence Length:** Calculates the total number of nucleotides.
- **GC Content:** Calculates the percentage of guanine (G) and cytosine (C).
- **Nucleotide Frequency:** Calculates the count and percentage of A, T, G and C.
- **DNA to RNA Transcription:** Converts thymine (T) into uracil (U).
- **Reverse Complement:** Generates the reverse complement of DNA sequences.
- **DNA Translation:** Translates complete DNA codons into their corresponding amino acid symbols.

## Technologies Used

- Python
- FASTA sequence format
- Bioinformatics
- Git
- GitHub
- Visual Studio Code

## Project Structure

```text
Advanced-FASTA-Analyzer/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── sample.fasta
│   └── test_sequence.fasta
│
└── src/
    └── analyzer.py
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/srkruthikabt23-glitch/fasta-sequence-analyzer.git
```

### 2. Navigate to the project directory

```bash
cd fasta-sequence-analyzer
```

### 3. Run the application

```bash
python app.py
```

The application uses `data/sample.fasta` as its default input.

To analyse another FASTA file, provide its path:

```bash
python app.py data/test_sequence.fasta
```

No external Python packages are currently required.

## Sample FASTA Input

```text
>Gene_1
ATGCGATCGATCG
>Gene_2
ATGCGCGCATATA
>Gene_3
ATGCCCGGGTTAA
```

The application identifies each sequence separately and displays its analysis results.

## Error Handling

The application also handles invalid DNA sequences.

For example:

```text
>Gene_1
ATGCGATCG
>Gene_2
ATGXCGATCG
```

The invalid character `X` is identified, and the application skips the affected sequence while continuing to analyse valid records.

## Learning Outcomes

Through this project, I am developing practical skills in:

- Python programming for bioinformatics.
- FASTA file parsing and sequence processing.
- DNA sequence validation.
- Nucleotide composition analysis.
- Biological sequence transformations.
- Command-line application development.
- Git-based version control and GitHub repository management.

## Future Improvements

- Start and stop codon-aware translation.
- Reading-frame identification and analysis.
- Improved handling of large FASTA files.
- Graphical representation of nucleotide composition and GC content.
- Automated testing using pytest.
- Graphical user interface for interactive sequence analysis.

## Author

**S. R. Kruthika**

B.E. Biotechnology Student

Interested in Bioinformatics, Computational Biology and Genomics.

GitHub: [srkruthikabt23-glitch](https://github.com/srkruthikabt23-glitch)