import argparse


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


def main():
    args = parse_arguments()

    print("Plik wejsciowy:", args.input_file)
    print("Plik wyjsciowy:", args.output_file)


if __name__ == "__main__":
    main()