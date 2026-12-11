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
    def size(self):
        return len(self.items)
    def is_empty(self):
        return self.size() == 0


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

def check_documents(tokens):
    stack = Stack()
    doctype_seen = False
    html_seen = False
    head_seen = False
    body_seen = False
    for kind, value, line, self_closing in tokens:
        depth = stack.size()
        if kind == "doctype":
            if doctype_seen or html_seen:
                return f"Line {line}: <!DOCTYPE html> must appear once, before <html>"
            doctype_seen = True
        elif kind == "open":
            if value == "html":
                if not doctype_seen:
                    return f"Line {line}: missing <!DOCTYPE html> before <html>"
                if html_seen or depth != 0:
                    return f"Line {line}: only one <html> root is allowed"
                html_seen = True
            elif value == "head":
                if depth != 1 or head_seen or body_seen:
                    return f"Line {line}: <head> must be the first child of <html>"
                head_seen = True
            elif value == "body":
                if depth != 1 or not head_seen or body_seen:
                    return f"Line {line}: <body> must come right after <head>"
                body_seen = True
            elif depth == 0:
                return f"Line {line}: <{value}> must be inside <html>"
            elif depth == 1:
                return f"Line {line}: only <head> and <body> are allowed directly inside <html>"            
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
        elif kind == "text":
            if value.strip() == "":
                continue
            if depth < 2 or (depth == 2 and stack.peek()[0] == "head"):
                leading = value[:len(value) - len(value.lstrip())]
                return f"Line {line + leading.count(chr(10))}: text is not allowed here"
    if not stack.is_empty():
        name, line = stack.pop()
        return f"Line {line}: <{name}> is never closed"
    if not doctype_seen:
        return "Line 1: missing <!DOCTYPE html>"
    if not html_seen:
        return "Line 1: missing <html>"
    if not head_seen:
        return "missing <head> inside <html>"
    if not body_seen:
        return "missing <body> inside <html>"
    return None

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

error = check_documents(tokens)
if error is not None:
    print(error)
    sys.exit(1)



print("Valid HTML under the assignment rules")