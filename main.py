with open("students.txt", "r") as file:
    lines = file.readlines()

results = []

for line in lines:
    parts = line.strip().split(",")
    name = parts[0]
    marks =  parts[1:]

    for i in range(len(marks)):
        marks[i] = int(marks[i])
        
    average = sum(marks) / len(marks)
    results.append(f"{name} - {average:.2f}\n")

with open("results.txt", "w") as file:
    file.writelines(results)

print("Results have been written to results.txt successfully.")
