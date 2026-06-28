import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml


class ConversionError(Exception):
    pass


SUPPORTED_EXTENSIONS = [".json", ".yml", ".yaml", ".xml"]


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


def check_paths(input_path, output_path):
    try:
        if input_path.resolve() == output_path.resolve():
            raise ConversionError("Plik wejsciowy i wyjsciowy nie moga byc takie same.")
    except FileNotFoundError:
        pass


def prepare_output_directory(output_path):
    output_directory = output_path.parent

    if str(output_directory) and not output_directory.exists():
        output_directory.mkdir(parents=True, exist_ok=True)


def load_json(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if data is None:
            raise ConversionError("Plik JSON jest pusty.")

        return data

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


def sanitize_xml_tag(tag):
    tag = str(tag)
    tag = re.sub(r"[^a-zA-Z0-9_.-]", "_", tag)

    if not tag:
        return "item"

    if not re.match(r"[a-zA-Z_]", tag[0]):
        tag = "item_" + tag

    return tag


def element_to_data(element):
    children = list(element)

    if not children:
        return element.text if element.text is not None else ""

    if all(child.tag == "item" for child in children):
        return [element_to_data(child) for child in children]

    result = {}

    for child in children:
        child_data = element_to_data(child)

        if child.tag in result:
            if not isinstance(result[child.tag], list):
                result[child.tag] = [result[child.tag]]

            result[child.tag].append(child_data)
        else:
            result[child.tag] = child_data

    return result


def add_data_to_element(parent, data):
    if isinstance(data, dict):
        for key, value in data.items():
            child = ET.SubElement(parent, sanitize_xml_tag(key))
            add_data_to_element(child, value)

    elif isinstance(data, list):
        for item in data:
            child = ET.SubElement(parent, "item")
            add_data_to_element(child, item)

    else:
        parent.text = str(data)


def load_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()

        if root is None:
            raise ConversionError("Plik XML jest pusty.")

        return {root.tag: element_to_data(root)}

    except ET.ParseError:
        raise ConversionError("Plik XML ma niepoprawna skladnie.")
    except OSError:
        raise ConversionError("Nie udalo sie odczytac pliku XML.")


def save_xml(data, file_path):
    try:
        if isinstance(data, dict) and len(data) == 1:
            root_name = list(data.keys())[0]
            root_data = data[root_name]
            root = ET.Element(sanitize_xml_tag(root_name))
            add_data_to_element(root, root_data)
        else:
            root = ET.Element("root")
            add_data_to_element(root, data)

        tree = ET.ElementTree(root)
        ET.indent(tree, space="    ")
        tree.write(file_path, encoding="utf-8", xml_declaration=True)

    except OSError:
        raise ConversionError("Nie udalo sie zapisac pliku XML.")


def load_data(file_path):
    extension = file_path.suffix.lower()

    if extension == ".json":
        return load_json(file_path)

    if extension in [".yml", ".yaml"]:
        return load_yaml(file_path)

    if extension == ".xml":
        return load_xml(file_path)

    raise ConversionError("Nieobslugiwany format pliku wejsciowego.")


def save_data(data, file_path):
    extension = file_path.suffix.lower()

    if extension == ".json":
        save_json(data, file_path)
        return

    if extension in [".yml", ".yaml"]:
        save_yaml(data, file_path)
        return

    if extension == ".xml":
        save_xml(data, file_path)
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
        check_paths(input_path, output_path)
        prepare_output_directory(output_path)

        data = load_data(input_path)
        save_data(data, output_path)

        print("Konwersja zakonczona poprawnie.")

    except ConversionError as error:
        print("Blad:", error)
        sys.exit(1)


if __name__ == "__main__":
    main()