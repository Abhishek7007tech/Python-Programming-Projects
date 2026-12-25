"""Write text to a file and read it back."""

from pathlib import Path

def main():
    file_path = Path("my_notes.txt")
    text = input("Enter a note to save: ")
    try:
        file_path.write_text(text + "\n", encoding="utf-8")
        saved_text = file_path.read_text(encoding="utf-8")
        print(f"\nSaved in: {file_path.resolve()}")
        print("File contents:")
        print(saved_text)
    except OSError as error:
        print("File error:", error)

if __name__ == "__main__":
    main()
