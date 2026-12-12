marks = {
    "Neel": 100,
    "Shubham": 56,
    "Rohan": 23,
    0: "Neel"
}

# print(marks.items())
# print(marks.keys())
# print(marks.values())
# marks.update({"Neel": 99, "Renuka": 100})
# print(marks)

print(marks.get("Neel2")) # Prints None
print(marks["Neel2"]) # Returns an error