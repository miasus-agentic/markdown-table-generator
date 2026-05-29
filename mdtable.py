#!/usr/bin/env python3
"""
Markdown Table Generator
Convert CSV, JSON, TSV to beautiful markdown tables
"""

import sys
import csv
import json
import argparse
from typing import List, Dict, Any


def parse_csv(content: str, delimiter: str = ',') -> tuple:
    """Parse CSV content and return headers and rows"""
    lines = content.strip().split('\n')
    reader = csv.reader(lines, delimiter=delimiter)
    rows = list(reader)
    if not rows:
        return [], []
    return rows[0], rows[1:]


def parse_json(content: str) -> tuple:
    """Parse JSON content and return headers and rows"""
    data = json.loads(content)
    if not data:
        return [], []
    
    if isinstance(data, list) and isinstance(data[0], dict):
        headers = list(data[0].keys())
        rows = [[str(item.get(h, '')) for h in headers] for item in data]
        return headers, rows
    
    raise ValueError("JSON must be an array of objects")


def calculate_widths(headers: List[str], rows: List[List[str]]) -> List[int]:
    """Calculate optimal column widths"""
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            if i < len(widths):
                widths[i] = max(widths[i], len(str(cell)))
    return widths


def format_cell(content: str, width: int, align: str = 'left') -> str:
    """Format a single cell with alignment"""
    content = str(content)
    if align == 'center':
        return content.center(width)
    elif align == 'right':
        return content.rjust(width)
    else:
        return content.ljust(width)


def generate_separator(widths: List[int], align: str = 'left') -> str:
    """Generate the separator row"""
    separators = []
    for width in widths:
        if align == 'center':
            sep = ':' + '-' * (width - 2) + ':'
        elif align == 'right':
            sep = '-' * (width - 1) + ':'
        else:
            sep = '-' * width
        separators.append(sep)
    return '|' + '|'.join(separators) + '|'


def generate_table(headers: List[str], rows: List[List[str]], align: str = 'left') -> str:
    """Generate the complete markdown table"""
    if not headers:
        return ""
    
    widths = calculate_widths(headers, rows)
    
    # Header row
    header_cells = [format_cell(h, w, align) for h, w in zip(headers, widths)]
    table = '| ' + ' | '.join(header_cells) + ' |\n'
    
    # Separator
    table += generate_separator(widths, align) + '\n'
    
    # Data rows
    for row in rows:
        cells = [format_cell(row[i] if i < len(row) else '', widths[i], align) 
                 for i in range(len(headers))]
        table += '| ' + ' | '.join(cells) + ' |\n'
    
    return table


def detect_format(filename: str) -> str:
    """Detect file format from extension"""
    if filename.endswith('.json'):
        return 'json'
    elif filename.endswith('.tsv'):
        return 'tsv'
    else:
        return 'csv'


def main():
    parser = argparse.ArgumentParser(
        description='Generate markdown tables from CSV, JSON, or TSV data'
    )
    parser.add_argument('input', help='Input file (use - for stdin)')
    parser.add_argument('-a', '--align', choices=['left', 'center', 'right'], 
                        default='left', help='Column alignment')
    parser.add_argument('-f', '--format', choices=['csv', 'json', 'tsv', 'auto'],
                        default='auto', help='Input format')
    parser.add_argument('-o', '--output', help='Output file (default: stdout)')
    parser.add_argument('--no-header', action='store_true',
                        help='Treat first row as data')
    
    args = parser.parse_args()
    
    # Read input
    if args.input == '-':
        content = sys.stdin.read()
        file_format = args.format if args.format != 'auto' else 'csv'
    else:
        with open(args.input, 'r') as f:
            content = f.read()
        file_format = args.format if args.format != 'auto' else detect_format(args.input)
    
    # Parse based on format
    try:
        if file_format == 'json':
            headers, rows = parse_json(content)
        elif file_format == 'tsv':
            headers, rows = parse_csv(content, delimiter='\t')
        else:
            headers, rows = parse_csv(content)
        
        if args.no_header and headers:
            rows.insert(0, headers)
            headers = [f'Column{i+1}' for i in range(len(headers))]
        
        # Generate table
        table = generate_table(headers, rows, args.align)
        
        # Output
        if args.output:
            with open(args.output, 'w') as f:
                f.write(table)
            print(f"Table written to {args.output}", file=sys.stderr)
        else:
            print(table)
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
