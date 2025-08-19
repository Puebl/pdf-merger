import argparse
from PyPDF2 import PdfMerger


def main():
    ap = argparse.ArgumentParser(description='Merge PDF files')
    ap.add_argument('--out', required=True, help='Output PDF path')
    ap.add_argument('inputs', nargs='+', help='Input PDF files in order')
    args = ap.parse_args()

    merger = PdfMerger()
    for f in args.inputs:
        merger.append(f)
    with open(args.out, 'wb') as fp:
        merger.write(fp)
    print('Merged into', args.out)

if __name__ == '__main__':
    main()
