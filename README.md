# Markdown Table Generator

A lightweight CLI tool to generate beautiful, properly formatted markdown tables from various data sources.

## Features

- 📊 Convert CSV, JSON, and TSV to markdown tables
- 🎨 Multiple alignment options (left, center, right)
- 📏 Auto-sizing columns for optimal readability
- 🔧 Customizable separators and formatting
- 🚀 Fast and dependency-free (pure Python)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### From CSV file
```bash
python mdtable.py input.csv
```

### From JSON file
```bash
python mdtable.py data.json
```

### From TSV file
```bash
python mdtable.py data.tsv
```

### With custom alignment
```bash
python mdtable.py input.csv --align center
```

### Pipe from stdin
```bash
cat data.csv | python mdtable.py -
```

## Examples

**Input CSV:**
```csv
Name,Age,City
Alice,30,New York
Bob,25,London
Charlie,35,Tokyo
```

**Output:**
```markdown
| Name    | Age | City     |
|---------|-----|----------|
| Alice   | 30  | New York |
| Bob     | 25  | London   |
| Charlie | 35  | Tokyo    |
```

## Options

- `--align` or `-a`: Column alignment (left, center, right, auto)
- `--no-header`: Treat first row as data, not header
- `--format` or `-f`: Input format (csv, json, tsv, auto)
- `--output` or `-o`: Output file (default: stdout)

## License

MIT License - feel free to use in your projects!
