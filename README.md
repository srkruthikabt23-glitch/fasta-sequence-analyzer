# Advanced FASTA Sequence Analyzer

A Python-based bioinformatics tool for analysing DNA sequences stored in FASTA format.

## Project Overview

The Advanced FASTA Sequence Analyzer is a command-line application developed using Python to perform fundamental DNA sequence analysis.

It processes nucleotide sequences from FASTA files and generates useful sequence statistics and biological transformations.

This project demonstrates the application of Python programming to basic bioinformatics workflows.

## Features

- **FASTA File Reading:** Reads nucleotide sequences from FASTA files.
- **Sequence Length:** Calculates the total number of nucleotides.
- **GC Content:** Determines the percentage of guanine (G) and cytosine (C).
- **Nucleotide Frequency:** Calculates the count and percentage of individual nucleotides (A, T, G and C).
- **DNA to RNA Transcription:** Converts DNA sequences into RNA sequences by replacing thymine (T) with uracil (U).
- **Reverse Complement:** Generates the reverse complement of a DNA sequence.
- **DNA Translation:** Converts nucleotide sequences into corresponding amino acid sequences using a codon table.
- **Sequence Validation:** Checks DNA sequences for invalid nucleotide characters.

## Technologies Used

- Python
- Bioinformatics
- FASTA sequence format
- Git and GitHub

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
│   └── sample.fasta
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

No external Python packages are currently required.

## Sample Input

The application uses a sample FASTA file located in `data/sample.fasta`.

```text
>Sample_DNA_Sequence
ATGCGATCGATCGATCGATCGATCGATCGATCG
```

## Learning Outcomes

Through this project, I am developing practical skills in:

- Python programming for bioinformatics.
- DNA sequence analysis and nucleotide composition.
- Biological sequence transformations.
- FASTA file processing.
- Git-based version control and collaborative development workflows.

## Future Improvements

- Support for multiple FASTA sequences.
- Improved handling of large FASTA files.
- Enhanced biological sequence validation.
- Start and stop codon-aware translation.
- Graphical representation of nucleotide composition and GC content.
- Automated testing using pytest.

## Author

**S. R. Kruthika**

B.E. Biotechnology Student  
Interested in Bioinformatics, Computational Biology and Genomics.