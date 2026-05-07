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