import sys
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[-1]
    def is_empty(self):
        return len(self.items) == 0

def read_file(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        print(f"Error: cannot open {path}")
        return None
    except UnicodeDecodeError:
        print(f"Error: {path} is not valid UTF-8")
        return None

def parse_tag(piece, line):
    inner = piece[1:-1].strip()

    if inner.startswith("!"):
        words = inner[1:].lower().split()
        if words == ["doctype", "html"]:
            return ("doctype", "html", line, False), None
        return None, f"Line {line}: malformed doctype {piece}"

    if inner.startswith("/"):
        name = inner[1:].strip().lower()
        if not (name.isalnum() and name[0].isalpha()):
            return None, f"Line {line}: malformed closing tag {piece}"
        return ("close", name, line, False), None

    self_closing = inner.endswith("/")
    if self_closing:
        inner = inner[:-1]
    words = inner.split()
    if len(words) == 0:
        return None, f"Line {line}: malformed tag {piece}"
    name = words[0].lower()
    if not (name.isalnum() and name[0].isalpha()):
        return None, f"Line {line}: malformed tag {piece}"
    return ("open", name, line, self_closing), None

def tokenize(source):
    tokens = []
    i = 0
    line = 1
    while i < len(source):
        if source[i] == "<":
            if source.startswith("<!--", i):
                end = source.find("-->", i + 4)
                if end == -1:
                    return None, f"Line {line}: unfinished comment"
                piece = source[i:end + 3]
                tokens.append(("comment", piece, line, False))
            else:
                j = i + 1
                quote = None
                while j < len(source):
                    ch = source[j]
                    if quote is None:
                        if ch == '"' or ch == "'":
                            quote = ch
                        elif ch == ">":
                            break
                    elif ch == quote:
                        quote = None
                    j = j + 1
                if j == len(source):
                    return None, f"Line {line}: unfinished tag"
                piece = source[i:j + 1]
                token, error = parse_tag(piece, line)
                if error is not None:
                    return None, error
                tokens.append(token)
        else:
            end = source.find("<", i)
            if end == -1:
                end = len(source)
            piece = source[i:end]
            tokens.append(("text", piece, line, False))
        line += piece.count("\n")
        i = i + len(piece)
    return tokens, None

VOID_TAGS = ["br", "hr", "img", "meta", "link", "input"]

def check_nesting(tokens):
    stack = Stack()
    for kind, value, line, self_closing in tokens:
        if kind == "open":
            if value in VOID_TAGS:
                continue
            if self_closing:
                return f"Line {line}: <{value} /> is not a void element, it needs </{value}>"
            stack.push((value, line))
        elif kind == "close":
            if value in VOID_TAGS:
                return f"Line {line}: void element <{value}> must not have a closing tag"
            if stack.is_empty():
                return f"Line {line}: found </{value}> but no tag is open"
            top_name, top_line = stack.peek()
            if top_name != value:
                return f"Line {line}: Expected </{top_name}>, found </{value}>"
            stack.pop()
    if not stack.is_empty():
        name, line = stack.pop()
        return f"Line {line}: <{name}> is never closed"
    return None

def check_structure(tokens):
    depth = 0
    seen_doctype = False
    seen_html = False
    seen_head = False
    seen_body = False
    section = None

    for kind, value, line, self_closing in tokens:
        if kind == "comment":
            continue

        if kind == "text":
            if value.strip() == "":
                continue
            if depth < 2 or (depth == 2 and section == "head"):
                leading = value[:len(value) - len(value.lstrip())]
                return f"Line {line + leading.count(chr(10))}: text is not allowed here"
            continue

        if kind == "doctype":
            if seen_doctype or seen_html:
                return f"Line {line}: <!DOCTYPE html> must appear once, before <html>"
            seen_doctype = True
            continue

        if kind == "open":
            if value == "html":
                if not seen_doctype:
                    return f"Line {line}: missing <!DOCTYPE html> before <html>"
                if depth != 0 or seen_html:
                    return f"Line {line}: only one <html> root is allowed"
                seen_html = True
            elif value == "head":
                if depth != 1 or seen_head or seen_body:
                    return f"Line {line}: <head> must be the first child of <html>"
                seen_head = True
                section = "head"
            elif value == "body":
                if depth != 1 or not seen_head or seen_body:
                    return f"Line {line}: <body> must come right after <head>"
                seen_body = True
                section = "body"
            elif depth == 0:
                return f"Line {line}: <{value}> must be inside <html>"
            elif depth == 1:
                return f"Line {line}: only <head> and <body> are allowed directly inside <html>"
            if value not in VOID_TAGS:
                depth = depth + 1

        elif kind == "close":
            depth = depth - 1
            if depth == 1:
                section = None

    if not seen_doctype:
        return "Line 1: missing <!DOCTYPE html>"
    if not seen_html:
        return "Line 1: missing <html>"
    if not seen_head:
        return "missing <head> inside <html>"
    if not seen_body:
        return "missing <body> inside <html>"
    return None

def error_line(message):
    if message.startswith("Line "):
        return int(message.split(":")[0][5:])
    return 999999

if len(sys.argv) != 2:
    print("Usage: python3 validator.py <file.html>")
    sys.exit(1)

source = read_file(sys.argv[1])
if source is None:
    sys.exit(1)

tokens, error = tokenize(source)
if error is not None:
    print(error)
    sys.exit(1)

nesting_error = check_nesting(tokens)
structure_error = check_structure(tokens)

if nesting_error is not None and structure_error is not None:
    if error_line(structure_error) < error_line(nesting_error):
        print(structure_error)
    else:
        print(nesting_error)
    sys.exit(1)
if nesting_error is not None:
    print(nesting_error)
    sys.exit(1)
if structure_error is not None:
    print(structure_error)
    sys.exit(1)

print("Valid HTML under the assignment rules")