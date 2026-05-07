# Simple Code Generator

A beginner-friendly Python project that generates simple HTML code snippets based on user input.

---

## Features

- Generate HTML button code
- Generate HTML heading code
- Generate HTML image code
- Simple and easy Python project
- Beginner-friendly

---

## Project Structure

simple-code-generator/

├── main.py

├── index.html

└── README.md

---

## main.py

```python
print("=== Simple AI Code Generator ===")

topic = input("Enter topic (button / heading / image): ")

if topic == "button":
    code = "<button>Click Me</button>"

elif topic == "heading":
    code = "<h1>Hello World</h1>"

elif topic == "image":
    code = '<img src="image.jpg" alt="image">'

else:
    code = "Code not found"

print("\nGenerated Code:\n")
print(code)