import sys
import argparse
from src.engine import evaluate

def main():
    parser = argparse.ArgumentParser(description='Simple Calculator')
    parser.add_argument('expression', type=str, help='The mathematical expression to evaluate')
    args = parser.parse_args()
    
    try:
        result = evaluate(args.expression)
        print(result)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
