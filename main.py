"""
Abstract Syntax Tree (AST) Generator & Visualizer
Subject: Compiler Design | Language: Python 3

Run:
    python main.py

Example expression:
    a + b * 5
"""

from dataclasses import dataclass
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


@dataclass
class Token:
    kind: str
    value: str


@dataclass
class ASTNode:
    kind: str
    value: str
    left: "ASTNode | None" = None
    right: "ASTNode | None" = None


class Lexer:
    """Converts source text into a sequence of tokens."""

    def __init__(self, source):
        self.source = source
        self.position = 0

    def tokenize(self):
        tokens = []
        while self.position < len(self.source):
            ch = self.source[self.position]

            if ch.isspace():
                self.position += 1

            elif ch.isdigit():
                start = self.position
                while self.position < len(self.source) and self.source[self.position].isdigit():
                    self.position += 1
                tokens.append(Token("NUMBER", self.source[start:self.position]))

            elif ch.isalpha() or ch == "_":
                start = self.position
                while self.position < len(self.source) and (
                    self.source[self.position].isalnum() or self.source[self.position] == "_"
                ):
                    self.position += 1
                tokens.append(Token("IDENTIFIER", self.source[start:self.position]))

            elif ch in "+-*/()":
                tokens.append(Token(ch, ch))
                self.position += 1

            else:
                raise SyntaxError(f"Invalid character: {ch!r}")

        tokens.append(Token("EOF", ""))
        return tokens


class Parser:
    """Recursive-descent parser with arithmetic operator precedence."""

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        return self.tokens[self.position]

    def eat(self, expected_kind):
        token = self.current()
        if token.kind != expected_kind:
            found = token.value if token.value else "end of input"
            raise SyntaxError(f"Expected {expected_kind}, found {found}")
        self.position += 1
        return token

    def parse(self):
        node = self.expression()
        if self.current().kind != "EOF":
            raise SyntaxError(f"Unexpected token: {self.current().value}")
        return node

    def expression(self):
        node = self.term()
        while self.current().kind in ("+", "-"):
            operator = self.current().value
            self.position += 1
            node = ASTNode("operator", operator, node, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current().kind in ("*", "/"):
            operator = self.current().value
            self.position += 1
            node = ASTNode("operator", operator, node, self.factor())
        return node

    def factor(self):
        token = self.current()

        if token.kind in ("NUMBER", "IDENTIFIER"):
            self.position += 1
            return ASTNode(token.kind.lower(), token.value)

        if token.kind == "(":
            self.position += 1
            node = self.expression()
            self.eat(")")
            return node

        if token.kind in ("+", "-"):
            self.position += 1
            return ASTNode("unary", "u" + token.value, self.factor())

        found = token.value if token.value else "end of input"
        raise SyntaxError(f"Unexpected token: {found}")


def tree_text(node, prefix="", is_last=True, is_root=True):
    """Returns a readable text-tree representation of the AST."""
    connector = "" if is_root else ("└── " if is_last else "├── ")
    lines = [prefix + connector + f"{node.value} [{node.kind}]"]
    children = [child for child in (node.left, node.right) if child is not None]

    for index, child in enumerate(children):
        child_prefix = prefix if is_root else prefix + ("    " if is_last else "│   ")
        lines.extend(tree_text(child, child_prefix, index == len(children) - 1, False))

    return lines


def to_dot(node):
    """Converts an AST into Graphviz DOT language."""
    lines = [
        "digraph AST {",
        '  node [shape=box, style="rounded,filled", fillcolor="#e8f0ff"];',
        '  edge [color="#64748b"];'
    ]
    counter = [0]

    def visit(current):
        node_id = f"n{counter[0]}"
        counter[0] += 1
        label = f"{current.value}\\n({current.kind})".replace('"', r'\\"')
        lines.append(f'  {node_id} [label="{label}"];')

        for child in (current.left, current.right):
            if child is not None:
                child_id = visit(child)
                lines.append(f"  {node_id} -> {child_id};")

        return node_id

    visit(node)
    lines.append("}")
    return "\n".join(lines)


class ASTApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AST Generator & Visualizer | Compiler Design")
        self.root.geometry("1000x680")
        self.root.minsize(780, 560)
        self.root.configure(bg="#f4f7fb")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=8, font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", background="#f4f7fb", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), foreground="#14213d")
        style.configure("Hint.TLabel", foreground="#52627a")

        container = ttk.Frame(root, padding=20)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Abstract Syntax Tree (AST)", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            container,
            text="Generator & Visualizer  •  Compiler Design Mini Project",
            style="Hint.TLabel"
        ).pack(anchor="w", pady=(2, 16))

        ttk.Label(container, text="Enter an arithmetic expression:").pack(anchor="w")
        input_row = ttk.Frame(container)
        input_row.pack(fill="x", pady=(6, 12))

        self.expression = tk.StringVar(value="a + b * 5")
        entry = ttk.Entry(input_row, textvariable=self.expression, font=("Consolas", 13))
        entry.pack(side="left", fill="x", expand=True, ipady=7)
        entry.bind("<Return>", lambda _event: self.generate())

        ttk.Button(input_row, text="Generate AST", command=self.generate).pack(
            side="left", padx=(10, 0)
        )

        ttk.Label(
            container,
            text="Examples:  a + b * 5     (x + 10) / y     total - 2 * count",
            style="Hint.TLabel"
        ).pack(anchor="w", pady=(0, 12))

        panes = ttk.Panedwindow(container, orient="horizontal")
        panes.pack(fill="both", expand=True)

        left = ttk.Labelframe(panes, text="AST Tree", padding=10)
        right = ttk.Labelframe(panes, text="Generated DOT (Graphviz)", padding=10)
        panes.add(left, weight=1)
        panes.add(right, weight=1)

        self.tree_output = tk.Text(
            left, wrap="none", font=("Consolas", 11), bg="#101827",
            fg="#e5edf8", insertbackground="white", relief="flat", padx=12, pady=12
        )
        self.tree_output.pack(fill="both", expand=True)

        self.dot_output = tk.Text(
            right, wrap="none", font=("Consolas", 10), bg="#101827",
            fg="#b9e3ff", insertbackground="white", relief="flat", padx=12, pady=12
        )
        self.dot_output.pack(fill="both", expand=True)

        bottom = ttk.Frame(container)
        bottom.pack(fill="x", pady=(12, 0))
        ttk.Button(bottom, text="Save DOT File", command=self.save_dot).pack(side="left")
        ttk.Label(
            bottom,
            text="Supports identifiers, integers, +  -  *  /  and parentheses",
            style="Hint.TLabel"
        ).pack(side="right")

        self.current_dot = ""
        self.generate()

    def generate(self):
        source = self.expression.get().strip()
        if not source:
            messagebox.showwarning("Input required", "Please enter an expression.")
            return

        try:
            tokens = Lexer(source).tokenize()
            ast = Parser(tokens).parse()
            self.current_dot = to_dot(ast)

            self.tree_output.delete("1.0", "end")
            self.tree_output.insert("end", "\n".join(tree_text(ast)))

            self.dot_output.delete("1.0", "end")
            self.dot_output.insert("end", self.current_dot)

        except (SyntaxError, IndexError) as error:
            messagebox.showerror("Expression error", str(error))

    def save_dot(self):
        if not self.current_dot:
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".dot",
            filetypes=[("Graphviz DOT files", "*.dot"), ("Text files", "*.txt")],
            initialfile="ast_tree.dot"
        )

        if path:
            with open(path, "w", encoding="utf-8") as file:
                file.write(self.current_dot)
            messagebox.showinfo("Saved", f"DOT file saved to:\n{path}")


if __name__ == "__main__":
    window = tk.Tk()
    ASTApp(window)
    window.mainloop()
