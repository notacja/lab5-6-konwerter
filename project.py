import argparse
import json
import sys
from pathlib import Path

import yaml


class ConversionError(Exception):
    pass


SUPPORTED_EXTENSIONS = [".json", ".yml", ".yaml"]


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


def check_extension(file_path):
    extension = file_path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ConversionError("Nieobslugiwany format pliku.")


def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        raise ConversionError("Plik JSON ma niepoprawna skladnie.")
    except OSError:
        raise ConversionError("Nie udalo sie odczytac pliku JSON.")


def save_json(data, file_path):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
    except OSError:
        raise ConversionError("Nie udalo sie zapisac pliku JSON.")


def load_yaml(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = yaml.safe_load(file)

        if data is None:
            raise ConversionError("Plik YAML jest pusty.")

        return data

    except yaml.YAMLError:
        raise ConversionError("Plik YAML ma niepoprawna skladnie.")
    except OSError:
        raise ConversionError("Nie udalo sie odczytac pliku YAML.")


def save_yaml(data, file_path):
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            yaml.safe_dump(data, file, allow_unicode=True, sort_keys=False)
    except yaml.YAMLError:
        raise ConversionError("Nie udalo sie poprawnie zapisac danych YAML.")
    except OSError:
        raise ConversionError("Nie udalo sie zapisac pliku YAML.")


def load_data(file_path):
    extension = file_path.suffix.lower()

    if extension == ".json":
        return load_json(file_path)

    if extension in [".yml", ".yaml"]:
        return load_yaml(file_path)

    raise ConversionError("Nieobslugiwany format pliku wejsciowego.")


def save_data(data, file_path):
    extension = file_path.suffix.lower()

    if extension == ".json":
        save_json(data, file_path)
        return

    if extension in [".yml", ".yaml"]:
        save_yaml(data, file_path)
        return

    raise ConversionError("Nieobslugiwany format pliku wyjsciowego.")


def main():
    args = parse_arguments()

    input_path = Path(args.input_file)
    output_path = Path(args.output_file)

    try:
        check_input_file(input_path)
        check_extension(input_path)
        check_extension(output_path)

        data = load_data(input_path)
        save_data(data, output_path)

        print("Konwersja zakonczona poprawnie.")

    except ConversionError as error:
        print("Blad:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()