#!/usr/bin/env python3
"""Analyze sequences in a FASTA file: length, GC content and composition.

Usage:
    python fasta_analyzer.py data/sample.fasta -o output/sequence_report.csv
"""
import argparse
import csv
from collections import Counter
from pathlib import Path


def read_fasta(file_path):
    """Return a list of (sequence_id, sequence). Multi-line sequences are joined."""
    records, name, parts = [], None, []
    with open(file_path) as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if name is not None:
                    records.append((name, "".join(parts)))
                name, parts = line[1:].split()[0], []
            else:
                if name is None:
                    raise ValueError("Not a FASTA file: sequence found before the first '>' line")
                parts.append(line.upper())
    if name is not None:
        records.append((name, "".join(parts)))
    return records


def analyze(sequence):
    """Length, GC% (G+C over A+C+G+T) and base counts for one sequence."""
    counts = Counter(sequence)
    a, c, g, t, n = (counts[b] for b in "ACGTN")
    other = len(sequence) - (a + c + g + t + n)
    acgt = a + c + g + t
    gc = round(100 * (g + c) / acgt, 2) if acgt else 0.0
    return len(sequence), gc, a, c, g, t, n, other


def main():
    parser = argparse.ArgumentParser(description="Report length, GC content and composition of FASTA sequences.")
    parser.add_argument("fasta", help="input FASTA file")
    parser.add_argument("-o", "--output", default="output/sequence_report.csv", help="output CSV file")
    args = parser.parse_args()

    records = read_fasta(args.fasta)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with open(out_path, "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sequence_id", "length", "gc_content_percent", "A", "C", "G", "T", "N", "other"])
        for name, seq in records:
            writer.writerow([name, *analyze(seq)])

    print(f"Analyzed {len(records)} sequences.")
    print(f"Report saved to: {out_path}")


if __name__ == "__main__":
    main()
