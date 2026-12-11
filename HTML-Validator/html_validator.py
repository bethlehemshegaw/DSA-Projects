import re
import sys


VOID_TAGS = {"br", "hr", "img", "meta", "link", "input"}
STRUCTURAL_TAGS = {"html", "head", "body"}


class HTMLValidationError(Exception):
    pass


class Stack:
    

    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0


class Tokenizer:
    

    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1

    def advance(self, end):
        self.line += self.source[self.position:end].count("\n")
        self.position = end

    def scan_tag(self):
        start = self.position
        start_line = self.line
        quote = None

        while self.position < len(self.source):
            char = self.source[self.position]

            if quote:
                if char == quote:
                    quote = None
            elif char in ("'", '"'):
                quote = char
            elif char == ">":
                end = self.position + 1
                raw = self.source[start:end]
                self.advance(end)
                return raw, start_line

            self.position += 1

        if quote:
            raise HTMLValidationError(
                f"Line {start_line}: Unclosed quoted attribute value."
            )

        raise HTMLValidationError(
            f"Line {start_line}: Unfinished tag; missing '>'."
        )

    def tokenize(self):
        tokens = []

        while self.position < len(self.source):
            start = self.position
            start_line = self.line

            
            if self.source[self.position] != "<":
                next_tag = self.source.find("<", self.position)

                if next_tag == -1:
                    next_tag = len(self.source)

                raw = self.source[self.position:next_tag]
                tokens.append(("text", raw, start_line))
                self.advance(next_tag)
                continue

            
            if self.source.startswith("<!--", self.position):
                end = self.source.find("-->", self.position + 4)

                if end == -1:
                    raise HTMLValidationError(
                        f"Line {start_line}: Unfinished HTML comment."
                    )

                end += 3
                raw = self.source[start:end]
                tokens.append(("comment", raw, start_line))
                self.advance(end)
                continue

            
            if self.source[self.position:self.position + 9].lower() == "<!doctype":
                raw, line = self.scan_tag()
                tokens.append(("doctype", raw, line))
                continue

            
            if self.source.startswith("<!", self.position):
                raise HTMLValidationError(
                    f"Line {start_line}: Unsupported or malformed declaration."
                )

            
            if self.source.startswith("<?", self.position):
                raise HTMLValidationError(
                    f"Line {start_line}: Processing instructions are not supported."
                )

            
            raw, line = self.scan_tag()
            tokens.append(("tag", raw, line))

        return tokens


class HTMLValidator:
    def __init__(self, source):
        self.source = source
        self.stack = Stack()

        self.doctype_seen = False
        self.root_seen = False
        self.root_closed = False

        self.head_seen = False
        self.head_closed = False

        self.body_seen = False
        self.body_closed = False

    def error(self, line, message):
        raise HTMLValidationError(f"Line {line}: {message}")

    def parse_tag(self, raw, line):
        """Validate tag syntax and extract its name and attributes."""

        content = raw[1:-1].strip()

        if not content:
            self.error(line, "Empty tag.")

        
        if content.startswith("/"):
            match = re.fullmatch(
                r"/\s*([A-Za-z][A-Za-z0-9:-]*)\s*",
                content
            )

            if not match:
                self.error(line, f"Malformed closing tag: {raw}")

            return "closing", match.group(1).lower(), False

        
        match = re.match(
            r"([A-Za-z][A-Za-z0-9:-]*)",
            content
        )

        if not match:
            self.error(line, f"Malformed tag: {raw}")

        name = match.group(1).lower()
        position = match.end()
        self_closing = False

        
        while position < len(content):
            while position < len(content) and content[position].isspace():
                position += 1

            if position == len(content):
                break

            if content[position] == "/":
                position += 1

                while position < len(content) and content[position].isspace():
                    position += 1

                if position != len(content):
                    self.error(line, f"Malformed tag: {raw}")

                self_closing = True
                break

            
            attr_match = re.match(
                r"[A-Za-z_:][A-Za-z0-9_.:-]*",
                content[position:]
            )

            if not attr_match:
                self.error(line, f"Malformed attribute in {raw}")

            position += attr_match.end()

            while position < len(content) and content[position].isspace():
                position += 1

            
            if position >= len(content) or content[position] != "=":
                self.error(
                    line,
                    "Attributes must have single- or double-quoted values."
                )

            position += 1

            while position < len(content) and content[position].isspace():
                position += 1

            if position >= len(content) or content[position] not in ("'", '"'):
                self.error(
                    line,
                    "Attribute values must be enclosed in quotes."
                )

            quote = content[position]
            position += 1

            value_end = content.find(quote, position)

            if value_end == -1:
                self.error(line, "Unclosed attribute value.")

            position = value_end + 1

        return "opening", name, self_closing

    def validate_text(self, text, line):
        if text.strip() == "":
            return

        if self.stack.is_empty():
            self.error(line, "Text is not allowed outside the HTML root.")

        current = self.stack.peek()["name"]

        if current == "html":
            self.error(line, "Text is not allowed directly inside <html>.")

        if current == "head":
            self.error(line, "Text is not allowed directly inside <head>.")

        

    def validate_doctype(self, raw, line):
        if raw.lower() != "<!doctype html>":
            self.error(line, "Expected <!DOCTYPE html>.")

        if self.doctype_seen:
            self.error(line, "Duplicate DOCTYPE declaration.")

        if self.root_seen:
            self.error(line, "DOCTYPE must appear before <html>.")

        self.doctype_seen = True

    def validate_opening_tag(self, name, self_closing, line):

        if name in VOID_TAGS:
            
            if name in STRUCTURAL_TAGS:
                self.error(line, "Invalid structural tag.")
            return

        if name in STRUCTURAL_TAGS:

            if self_closing:
                self.error(line, f"<{name}> cannot be self-closing.")

            if name == "html":
                if not self.doctype_seen:
                    self.error(line, "DOCTYPE must appear before <html>.")

                if self.root_seen:
                    self.error(line, "Only one <html> root is allowed.")

                if not self.stack.is_empty():
                    self.error(line, "<html> cannot be nested inside another tag.")

                self.root_seen = True

            elif name == "head":
                if not self.root_seen or self.root_closed:
                    self.error(line, "<head> must be inside <html>.")

                if self.stack.peek()["name"] != "html":
                    self.error(line, "<head> must be a direct child of <html>.")

                if self.head_seen:
                    self.error(line, "Only one <head> is allowed.")

                if self.body_seen:
                    self.error(line, "<head> must appear before <body>.")

                self.head_seen = True

            elif name == "body":
                if not self.root_seen or self.root_closed:
                    self.error(line, "<body> must be inside <html>.")

                if self.stack.peek()["name"] != "html":
                    self.error(line, "<body> must be a direct child of <html>.")

                if not self.head_seen or not self.head_closed:
                    self.error(line, "<head> must appear before <body>.")

                if self.body_seen:
                    self.error(line, "Only one <body> is allowed.")

                self.body_seen = True

        else:
            if not self.root_seen or self.root_closed:
                self.error(line, f"<{name}> is outside the HTML root.")

            if self.stack.is_empty():
                self.error(line, f"<{name}> is outside the HTML root.")

            parent = self.stack.peek()["name"]

            if parent == "html":
                self.error(
                    line,
                    f"<{name}> is not allowed directly inside <html>."
                )

        
        if self_closing and name not in VOID_TAGS:
            self.error(
                line,
                f"<{name}/> is not allowed; an explicit closing tag is required."
            )

        self.stack.push({"name": name, "line": line})

    def validate_closing_tag(self, name, line):

        if name in VOID_TAGS:
            self.error(line, f"Void element </{name}> must not have a closing tag.")

        if self.stack.is_empty():
            self.error(line, f"Unexpected closing tag </{name}>.")

        top = self.stack.peek()

        if top["name"] != name:
            self.error(
                line,
                f"Expected </{top['name']}>, found </{name}>."
            )

        self.stack.pop()

        if name == "head":
            self.head_closed = True

        elif name == "body":
            self.body_closed = True

        elif name == "html":
            if not self.head_closed:
                self.error(line, "The <head> element is missing or unclosed.")

            if not self.body_closed:
                self.error(line, "The <body> element is missing or unclosed.")

            self.root_closed = True

    def validate(self):
        tokenizer = Tokenizer(self.source)
        tokens = tokenizer.tokenize()

        for kind, raw, line in tokens:

            if kind == "comment":
                continue

            if kind == "text":
                self.validate_text(raw, line)
                continue

            if kind == "doctype":
                self.validate_doctype(raw, line)
                continue

            if kind == "tag":
                tag_type, name, self_closing = self.parse_tag(raw, line)

                if tag_type == "opening":
                    self.validate_opening_tag(name, self_closing, line)

                else:
                    self.validate_closing_tag(name, line)

        
        if not self.stack.is_empty():
            unclosed = self.stack.peek()

            self.error(
                unclosed["line"],
                f"Unclosed tag <{unclosed['name']}>."
            )

        if not self.doctype_seen:
            self.error(1, "Missing <!DOCTYPE html>.")

        if not self.root_seen:
            self.error(1, "Missing <html> root element.")

        if not self.root_closed:
            self.error(1, "The <html> root element is not closed.")

        if not self.head_seen:
            self.error(1, "Missing <head> element.")

        if not self.body_seen:
            self.error(1, "Missing <body> element.")

        return True


def main():
    if len(sys.argv) != 2:
        print("Usage: python html_validator.py <file.html>")
        return

    file_path = sys.argv[1]

    if not file_path.lower().endswith(".html"):
        print("Error: Please provide an HTML file (.html).")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            source = file.read()

    except (OSError, UnicodeError) as error:
        print(f"File error: {error}")
        return

    try:
        validator = HTMLValidator(source)
        validator.validate()

        print("Valid HTML under the assignment rules.")

    except HTMLValidationError as error:
        print(error)


if __name__ == "__main__":
    main()