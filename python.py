# File Read & Write Challenge — Error Handling Lab
import os
import sys

def get_output_filename(input_path: str) -> str:
    base, ext = os.path.splitext(input_path)
    if ext == "":
        ext = ".txt"
    return f"{base}_modified{ext}"

def read_file(path: str) -> list:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.readlines()
    except UnicodeDecodeError:
        # Try a fallback encoding before failing
        with open(path, "r", encoding="latin-1", errors="replace") as f:
            return f.readlines()

def write_file(path: str, lines: list) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)

def confirm(prompt: str) -> bool:
    while True:
        ans = input(prompt + " [y/n]: ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please answer 'y' or 'n'.")

def main():
    print("File Read & Write Challenge — Error Handling Lab")
    print("Enter the filename to read (or type 'q' to quit).")
    while True:
        path = input("Filename: ").strip()
        if not path:
            continue
        if path.lower() in ("q", "quit", "exit"):
            print("Goodbye.")
            sys.exit(0)

        if not os.path.exists(path):
            print(f"Error: File does not exist: {path}")
            continue
        if not os.path.isfile(path):
            print(f"Error: Not a regular file: {path}")
            continue
        if not os.access(path, os.R_OK):
            print(f"Error: File is not readable (permission denied): {path}")
            continue

        try:
            lines = read_file(path)
        except Exception as e:
            print(f"Error reading file: {e}")
            continue

        # Modify content: prefix each line with its line number
        modified_lines = []
        for i, line in enumerate(lines, start=1):
            # Keep trailing newline, but strip other trailing whitespace
            if line.endswith("\n"):
                core = line[:-1].rstrip()
                modified_lines.append(f"{i:4}: {core}\n")
            else:
                core = line.rstrip()
                modified_lines.append(f"{i:4}: {core}")

        out_path = get_output_filename(path)
        if os.path.exists(out_path):
            print(f"Output file already exists: {out_path}")
            if not confirm("Overwrite?"):
                print("Canceled. You can provide a different input file or delete/rename the output file.")
                continue

        try:
            write_file(out_path, modified_lines)
        except PermissionError:
            print(f"Error: Cannot write to output file (permission denied): {out_path}")
            continue
        except Exception as e:
            print(f"Error writing file: {e}")
            continue

        print(f"Success: Modified file written to {out_path}")
        # Ask if the user wants to process another file
        if not confirm("Process another file?"):
            print("Done. Exiting.")
            break

if __name__ == "__main__":
    main()