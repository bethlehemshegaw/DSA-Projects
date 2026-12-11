# HTML File Validator

**Course:** Data Structures and Algorithms  
**Programming Language:** Python

## About the Project

This project is an HTML File Validator developed using Python. It reads an HTML file and checks whether its tags are correctly written, nested, and closed.

The program uses a stack to keep track of opening tags and checks whether their corresponding closing tags follow the correct order.

## Files

- `html_validator.py` – Contains the main program, tokenizer, stack implementation, and HTML validation logic.
- `valid_sample.html` – Contains a valid HTML example about a webpage.
- `invalid_sample.html` – Contains an invalid HTML example about Gondar, used to test error detection.

## Stack Implementation

The program uses a stack implemented with a Python list.

The stack follows the Last In, First Out (LIFO) principle and includes four operations:

- `push()` – Adds an opening tag.
- `pop()` – Removes the top tag.
- `peek()` – Checks the top tag.
- `is_empty()` – Checks whether the stack is empty.

Each opening tag is stored together with its line number to help identify errors.

## How to Run

Make sure Python 3 is installed.

Open the project folder in the terminal and run:

**To check a valid HTML file:**

```bash
python html_validator.py valid_sample.html
```

**To check an invalid HTML file:**

```bash
python html_validator.py invalid_sample.html
```

## Expected Results

For a valid file:

```text
Valid HTML under the assignment rules.
```

For an invalid file, the program displays an error message with the line number and the problem found.

## Student Information
**Name** Bethlehem shegaw
**ID** UGR/3310/17