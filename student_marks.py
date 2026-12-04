m = int(input("Enter Mathematics mark: "))
p = int(input("Enter Python mark: "))
c = int(input("Enter Chemistry mark: "))

total = m + p + c

average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Total Marks =", total)
print("Average Marks =", average)
print("Grade =", grade)
