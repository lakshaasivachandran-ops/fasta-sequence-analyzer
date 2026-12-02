# FASTA Sequence Analyzer

This project uses Python to analyze DNA sequences stored in FASTA format. For every sequence in a file it reports the **length**, the **GC content** and the **nucleotide composition** (A, C, G, T, N, other). The results are saved as a CSV file.

## Public dataset

`data/sample.fasta` is NCBI Nucleotide record **NR_024570.1**, *Escherichia coli* strain U 5/41 16S ribosomal RNA gene, partial sequence (https://www.ncbi.nlm.nih.gov/nuccore/NR_024570.1).

## Python tools used

Only the standard library: `argparse`, `csv`, `collections.Counter`, `pathlib.Path`. Nothing to install (Python 3.6+).

## How to run

```bash
python fasta_analyzer.py data/sample.fasta -o output/sequence_report.csv
```

Use `python3` if `python` is not found. To analyze any other FASTA file, change the input path, no code changes needed:

```bash
python fasta_analyzer.py data/your_file.fasta -o output/your_report.csv
```

Expected terminal output:

```
Analyzed 1 sequences.
Report saved to: output/sequence_report.csv
```

## Input

A nucleotide FASTA file: one or more records, each starting with a `>` header line followed by sequence lines (one line or many; they are joined). Lowercase is accepted.

## Output

A CSV with one row per sequence:

`sequence_id, length, gc_content_percent, A, C, G, T, N, other`

Result for the sample file:

| sequence_id | length | gc_content_percent | A | C | G | T | N | other |
|---|---|---|---|---|---|---|---|---|
| NR_024570.1 | 1450 | 54.73 | 366 | 329 | 463 | 289 | 3 | 0 |

## Testing

`data/test_multi.fasta` is a small hand-made file with three records (one multi-line, one lowercase with an ambiguity code, one AT-rich). Running the script on it gives one row per record (`output/test_multi_report.csv`), confirming that multi-line sequences are joined correctly and that the script works on files other than the main sample.

## Decision: how GC content is calculated

GC content = (G + C) / (A + C + G + T) x 100. N and other ambiguity codes are excluded from the denominator, so unknown bases do not lower the GC figure. They are still reported in the `N` and `other` columns. In the sample, 3 of 1450 bases are N, so GC is 54.73% (not 54.62% if N were counted).
