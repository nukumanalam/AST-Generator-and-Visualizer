# PROJECT-BASED LEARNING (PBL) REPORT

## Abstract Syntax Tree (AST) Generator & Visualizer

**Subject:** Compiler Design  
**Project Type:** Mini Project

### Student Details
- Student Name: Nukuman Alam
- Student Code: BWU/BTS/24/687
- Department: Computer Science & Engineering
- University: Brainware University
- Semester: 5th
- Academic Year: 2026-2027
- Name of Faculty: Sourav Nag

---

## 1. Abstract
The Abstract Syntax Tree (AST) Generator & Visualizer is a Python-based educational application developed for the Compiler Design subject. It accepts arithmetic expressions, converts the input into tokens through lexical analysis, checks grammatical structure through syntax analysis, and constructs an Abstract Syntax Tree. The application displays the AST in a tree-like text format and generates Graphviz DOT notation for graphical rendering. It demonstrates how a compiler processes a source expression during its front-end stages.

## 2. Problem Statement
Understanding how a compiler transforms a source expression into a structured representation can be difficult when the process is explained only through theory. Students need a simple tool that shows the relationship between operators and operands and demonstrates how precedence and parentheses affect the expression structure.

## 3. Objectives
1. Implement a simple lexical analyzer for arithmetic expressions.
2. Implement syntax analysis using recursive-descent parsing.
3. Construct an Abstract Syntax Tree from valid expressions.
4. Demonstrate arithmetic operator precedence and parentheses.
5. Visualize the AST and export it in Graphviz DOT format.
6. Provide a simple graphical interface for experimentation.

## 4. Scope
The project supports integer constants, identifiers, addition, subtraction, multiplication, division, parentheses and unary plus/minus. It is intended as a learning demonstration of compiler front-end concepts. It is not a complete compiler and does not generate machine code.

## 5. Technologies Used
- Python 3: application logic
- Tkinter: graphical user interface
- Dataclasses: token and AST node representation
- Graphviz DOT language: graph description/export format
- Recursive-descent parsing: syntax analysis technique

## 6. System Design / Working
The application follows this sequence:

1. **Input:** User enters an arithmetic expression.
2. **Lexical Analysis:** Lexer scans the characters and creates tokens such as identifiers, numbers and operators.
3. **Syntax Analysis:** Parser checks the token sequence against the arithmetic grammar.
4. **AST Construction:** Parser creates nodes for operators and operands.
5. **Tree Output:** The AST is displayed in a readable tree format.
6. **DOT Export:** The AST is converted into DOT text and can be saved to a `.dot` file.

## 7. Grammar

```text
expression -> term (('+' | '-') term)*
term       -> factor (('*' | '/') factor)*
factor     -> NUMBER
           | IDENTIFIER
           | '(' expression ')'
           | ('+' | '-') factor
```

The grammar separates `expression` and `term` so multiplication and division have higher precedence than addition and subtraction.

## 8. Algorithms
### 8.1 Lexical Analysis
- Read the input from left to right.
- Skip whitespace.
- Group consecutive digits into NUMBER tokens.
- Group letters, digits and underscores into IDENTIFIER tokens (identifier starts with a letter or underscore).
- Recognize arithmetic operators and parentheses.
- Report an error for an unsupported character.

### 8.2 Recursive-Descent Parsing
- `expression()` parses addition and subtraction.
- `term()` parses multiplication and division.
- `factor()` parses numbers, identifiers, parentheses and unary operators.
- Each binary operator creates an AST node with left and right children.

### 8.3 AST Visualization
- Traverse the AST recursively.
- Print each node with its type.
- Generate a unique node identifier for each DOT node.
- Add directed edges from parent nodes to child nodes.

## 9. Test Cases

| No. | Input Expression | Expected AST Root | Purpose |
|---|---|---|---|
| 1 | `a + b` | `+` | Basic addition |
| 2 | `a + b * 5` | `+` | Operator precedence |
| 3 | `(x + 10) / y` | `/` | Parentheses |
| 4 | `a * b + c / d` | `+` | Multiple operators |
| 5 | `-(a + b) * 5` | `*` | Unary minus |

### Test Results
Run each expression in the GUI and record the observed result. Attach screenshots of the application and generated tree outputs in this section before final submission.

## 10. Results
The application successfully generates an AST for valid expressions within the supported grammar. The tree structure shows operator-operand relationships and precedence. The DOT output can be saved and optionally rendered using Graphviz.

## 11. Limitations
- Supports arithmetic expressions only.
- Supports integer numbers, not decimal or scientific notation.
- Does not perform semantic analysis or evaluate expressions.
- Does not generate intermediate code or machine code.
- Graphical rendering of DOT files requires Graphviz to be installed separately.

## 12. Future Enhancements
- Add floating-point numbers and comparison operators.
- Support assignment statements and variables.
- Add a graphical tree canvas inside the application.
- Add semantic analysis and expression evaluation.
- Extend the grammar to a small programming language.

## 13. Conclusion
The project demonstrates the basic compiler front-end workflow from lexical analysis to syntax analysis and AST construction. It provides a practical way to understand how expressions are represented structurally and how operator precedence is reflected in an AST. The project reinforces core Compiler Design concepts through a working Python application.

## 14. References
1. Aho, Lam, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools*.
2. Python Documentation: https://docs.python.org/3/
3. Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
4. Graphviz Documentation: https://graphviz.org/documentation/
