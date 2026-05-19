import argparse
import merge

def main():
    parser = argparse.ArgumentParser(description="Select a PDF file")
    subparsers = parser.add_subparsers(dest="action", required=True, help="Available actions")

    merge_parser = subparsers.add_parser("merge", help="Merge multiple PDF files")
    merge_parser.add_argument("--files", nargs="+", help="Files to merge")
    merge_parser.add_argument("--file_name", required=False, help="Name of file resulting from merge")

    args = parser.parse_args()
    try:
        if args.action == "merge":
            # starting merge files
            filename = args.file_name
            print("Merging files: ", args.files)
            merge.run(args.files, filename)
        if args.action == "cut":
            pass
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()