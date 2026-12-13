"""Intermediate: validate command-line arguments."""
import argparse

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Greet a person.")
    parser.add_argument("name")
    parser.add_argument("--uppercase", action="store_true")
    return parser

def main() -> None:
    args = build_parser().parse_args()
    message = f"Hello, {args.name}!"
    print(message.upper() if args.uppercase else message)

if __name__ == "__main__":
    main()
