#!/usr/bin/env python3
"""
PDF Splitter Tool
A simple command-line tool to split PDF files into individual pages or custom ranges.
"""

import argparse
import sys
from pathlib import Path
from PyPDF2 import PdfReader, PdfWriter


def split_pdf_by_pages(input_path, output_dir, page_ranges=None):
    """
    Split a PDF file into individual pages or specified ranges.
    
    Args:
        input_path (str): Path to the input PDF file
        output_dir (str): Directory to save the split PDF files
        page_ranges (list): List of page ranges (e.g., ['1-3', '5', '7-10'])
                           If None, splits into individual pages
    
    Returns:
        list: List of created output files
    """
    # Read the input PDF
    try:
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)
        print(f"Input PDF: {input_path}")
        print(f"Total pages: {total_pages}")
    except Exception as e:
        print(f"Error reading PDF: {e}", file=sys.stderr)
        return []
    
    # Create output directory if it doesn't exist
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    input_filename = Path(input_path).stem
    created_files = []
    
    # If no ranges specified, split into individual pages
    if page_ranges is None:
        print(f"\nSplitting into {total_pages} individual pages...")
        for page_num in range(total_pages):
            writer = PdfWriter()
            writer.add_page(reader.pages[page_num])
            
            output_file = output_path / f"{input_filename}_page_{page_num + 1}.pdf"
            with open(output_file, 'wb') as output_pdf:
                writer.write(output_pdf)
            
            created_files.append(str(output_file))
            print(f"  Created: {output_file.name}")
    
    # Split by specified ranges
    else:
        print(f"\nSplitting by specified ranges...")
        for range_idx, page_range in enumerate(page_ranges, 1):
            writer = PdfWriter()
            
            # Parse the range
            if '-' in page_range:
                start, end = map(int, page_range.split('-'))
                if start < 1 or end > total_pages or start > end:
                    print(f"  Warning: Invalid range '{page_range}', skipping...", file=sys.stderr)
                    continue
                pages = range(start - 1, end)
                range_label = f"{start}-{end}"
            else:
                page = int(page_range)
                if page < 1 or page > total_pages:
                    print(f"  Warning: Invalid page '{page_range}', skipping...", file=sys.stderr)
                    continue
                pages = [page - 1]
                range_label = str(page)
            
            # Add pages to writer
            for page_num in pages:
                writer.add_page(reader.pages[page_num])
            
            output_file = output_path / f"{input_filename}_pages_{range_label}.pdf"
            with open(output_file, 'wb') as output_pdf:
                writer.write(output_pdf)
            
            created_files.append(str(output_file))
            print(f"  Created: {output_file.name} (pages {range_label})")
    
    return created_files


def main():
    parser = argparse.ArgumentParser(
        description='Split PDF files into individual pages or custom ranges.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Split into individual pages
  %(prog)s input.pdf -o output_folder
  
  # Split by specific ranges
  %(prog)s input.pdf -o output_folder -r 1-5 10 15-20
  
  # Split with custom output directory
  %(prog)s document.pdf -o ./split_pdfs -r 1-10
        """
    )
    
    parser.add_argument('input', help='Input PDF file path')
    parser.add_argument('-o', '--output', default='output',
                        help='Output directory (default: output)')
    parser.add_argument('-r', '--ranges', nargs='+', metavar='RANGE',
                        help='Page ranges to split (e.g., 1-5 10 15-20). '
                             'If not specified, splits into individual pages.')
    
    args = parser.parse_args()
    
    # Validate input file
    if not Path(args.input).exists():
        print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
        sys.exit(1)
    
    # Perform the split
    created_files = split_pdf_by_pages(args.input, args.output, args.ranges)
    
    # Summary
    print(f"\n{'='*60}")
    print(f"Successfully created {len(created_files)} PDF file(s)")
    print(f"Output directory: {Path(args.output).absolute()}")
    print(f"{'='*60}")


if __name__ == '__main__':
    main()
