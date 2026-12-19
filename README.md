# Unzip_GZ_File

A lightweight Python utility for decompressing GZIP (`.gz`) files without requiring external software or third-party Python packages.

This repository contains two versions of the program, including a drag-and-drop version for simplifying routine file decompression.

## Requirements

- Python 3.10 or later recommended
- Python standard library modules: `gzip`, `shutil`, and `sys`

No additional packages or pip installations are required.

## Available Scripts

### 1. Original Python Script

**File:** `unzip_file_python.py`

The original version requires the user to manually specify the compressed filename within the Python script.

Example:

```python
zipped_file_name = "Homo_sapiens.GRCh38.111.gtf.gz"
```

Run the script to decompress the specified file.

### 2. Drag-and-Drop Python Script (Recommended)

**File:** `unzip_file_drag_and_drop.py`

This version allows users to decompress files without modifying the Python source code.

1. Download the Python script.
2. Drag and drop a `.gz` file onto the Python script in Windows File Explorer, provided `.py` files are associated with Python and drag-and-drop is supported by that association.
3. Wait for the decompression process to complete.
4. Press Enter to close the program.

Alternatively, the script can be executed from the command line:

```powershell
py -3.10 unzip_file_drag_and_drop.py "example.vcf.gz"
```

## Example File Types

The program is particularly useful for bioinformatics and genomic datasets.

| Compressed File | Decompressed File |
|---|---|
| example.gtf.gz | example.gtf |
| example.vcf.gz | example.vcf |
| example.fastq.gz | example.fastq |
| example.tsv.gz | example.tsv |
| example.txt.gz | example.txt |
| example.fasta.gz | example.fasta |

## Features

- No external dependencies
- Memory-efficient file decompression
- Supports large genomic and bioinformatics datasets
- Preserves the original compressed file
- Saves the decompressed file in the same directory
- Supports drag-and-drop and command-line execution through the updated script

**Note:** Existing decompressed files with the same filename will be overwritten.

## Original Code Reference

The core decompression approach was adapted from the following Stack Overflow discussion:

https://stackoverflow.com/questions/31028815/how-to-unzip-gz-file-using-python
