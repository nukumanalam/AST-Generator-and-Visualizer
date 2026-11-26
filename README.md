# Abstract Syntax Tree (AST) Generator & Visualizer

**Subject:** Compiler Design  
**Programming Language:** Python 3  
**Project Type:** PBL / Mini Project

## Overview
This project takes an arithmetic expression, performs lexical analysis and syntax analysis, constructs an Abstract Syntax Tree (AST), and displays the result in a desktop GUI. It also generates Graphviz DOT text that can be saved and rendered as a diagram.

## Features
- GUI built with Python Tkinter
- Lexical analysis (tokenizer)
- Recursive-descent syntax parser
- AST construction
- Operator precedence: `*` and `/` before `+` and `-`
- Parentheses and unary `+` / `-` support
- Text-tree visualization
- Graphviz DOT generation and export
- Error messages for invalid expressions

## Requirements
- Python 3.10+
- Tkinter (usually included with standard Python)
- No third-party Python packages required
- Optional: Graphviz for rendering DOT files as PNG/SVG

## Run on Windows
1. Download or clone this repository.
2. Open the project folder in PowerShell or VS Code terminal.
3. Run:

   ```powershell
   python main.py
   ```

4. Enter an expression in the app and click **Generate AST**.

**Important:** Type the expression inside the application's input box, not directly into PowerShell.

## Example
Input:

```text
a + b * 5
```

AST:

```text
+ [operator]
├── a [identifier]
└── * [operator]
    ├── b [identifier]
    └── 5 [number]
```

The multiplication node is nested under addition because multiplication has higher precedence.

## Supported grammar

```text
expression -> term (('+' | '-') term)*
term       -> factor (('*' | '/') factor)*
factor     -> NUMBER
           | IDENTIFIER
           | '(' expression ')'
           | ('+' | '-') factor
```

## Project structure

```text
AST_Generator_Visualizer/
├── main.py
├── README.md
├── PBL_Report.md
├── .gitignore
└── examples/
    ├── test_case_1_addition.dot
    ├── test_case_2_precedence.dot
    ├── test_case_3_parentheses.dot
    ├── test_case_4_multiple_operators.dot
    └── test_case_5_unary_minus.dot
```

## Optional: render a DOT file
Install Graphviz from https://graphviz.org/download/, then run:

```powershell
dot -Tpng examples/test_case_2_precedence.dot -o ast_output.png
```

## Academic details
- **Student Name:** Nukuman Alam
- **Student Code:** BWU/BTS/24/687
- **Department:** Computer Science & Engineering
- **University:** Brainware University
- **Semester:** 5th
- **Academic Year:** 2026-2027
- **Name of Faculty:** Sourav Nag
