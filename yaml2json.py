import sys, json, argparse, re

def parse_yaml_basic(text):
    """Very basic YAML-like parser for simple key: value files"""
    result = {}
    stack = [(result, -1)]
    for line in text.split("\n"):
        if not line.strip() or line.strip().startswith("#"): continue
        indent = len(line) - len(line.lstrip())
        while len(stack) > 1 and indent <= stack[-1][1]:
            stack.pop()
        m = re.match(r"(\s*)(\w[\w.-]*):\s*(.*)", line)
        if m:
            key, val = m.group(2), m.group(3).strip()
            if val == "":
                new_dict = {}
                stack[-1][0][key] = new_dict
                stack.append((new_dict, indent))
            elif val.startswith("["):
                stack[-1][0][key] = json.loads(val)
            elif val in ("true", "false"):
                stack[-1][0][key] = val == "true"
            elif val == "null":
                stack[-1][0][key] = None
            else:
                try: stack[-1][0][key] = int(val)
                except ValueError:
                    try: stack[-1][0][key] = float(val)
                    except ValueError: stack[-1][0][key] = val.strip("\"\'")
    return result

def main():
    p = argparse.ArgumentParser(description="YAML-like to JSON converter")
    p.add_argument("file", nargs="?")
    p.add_argument("-c", "--compact", action="store_true")
    args = p.parse_args()
    text = open(args.file).read() if args.file else sys.stdin.read()
    result = parse_yaml_basic(text)
    print(json.dumps(result, indent=None if args.compact else 2))

if __name__ == "__main__":
    main()
