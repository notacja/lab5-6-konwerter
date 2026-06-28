import argparse
import json
import sys
from pathlib import Path


class ConversionError(Exception):
    pass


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


def check_input_file(file_path):
    if not file_path.exists():
        raise ConversionError("Plik wejsciowy nie istnieje.")

    if not file_path.is_file():
        raise ConversionError("Podana sciezka nie jest plikiem.")


def check_json_extension(file_path):
    if file_path.suffix.lower() != ".json":
        raise ConversionError("Na tym etapie program obsluguje tylko pliki JSON.")


def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        raise ConversionError("Plik JSON ma niepoprawna skladnie.")


def save_json(data, file_path):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except OSError:
        raise ConversionError("Nie udalo sie zapisac pliku wyjsciowego.")


def main():
    args = parse_arguments()

    input_path = Path(args.input_file)
    output_path = Path(args.output_file)

    try:
        check_input_file(input_path)
        check_json_extension(input_path)
        check_json_extension(output_path)

        data = load_json(input_path)
        save_json(data, output_path)

        print("Konwersja JSON zakonczona poprawnie.")

    except ConversionError as error:
        print("Blad:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()