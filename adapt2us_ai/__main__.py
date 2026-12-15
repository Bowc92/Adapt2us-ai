"""Run a local model directory or one-shot chat without paid fallback."""
import argparse
import sys
from .core import chat, local_models

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("models", help="List downloaded local chat models")
    ask = sub.add_parser("chat", help="Read a prompt from standard input")
    ask.add_argument("--model", required=True)
    args = parser.parse_args(argv)
    try:
        if args.action == "models":
            for model in local_models():
                print(model)
        else:
            prompt = sys.stdin.read(8001).strip()
            result = chat([{"role": "user", "content": prompt}], args.model)
            print(result["content"])
        return 0
    except (OSError, ValueError, KeyError, IndexError, TypeError):
        print("Local Lemonade unavailable or invalid request. Check the server, model and configuration.", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
