import argparse
import json
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Konwerter plikow JSON, YAML i XML."
    )

    parser.add_argument(
        "input_file",
        help="Sciezka do pliku wejsciowego"
    )

    parser.add_argument(
        "output_file",
        help="Sciezka do pliku wyjsciowego"
    )

    return parser.parse_args()


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def main():
    args = parse_arguments()

    input_path = Path(args.input_file)
    output_path = Path(args.output_file)

    data = load_json(input_path)
    save_json(data, output_path)

    print("Konwersja JSON zakonczona poprawnie.")


if __name__ == "__main__":
    main()