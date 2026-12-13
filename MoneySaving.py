passed = 0
distinction = 0

for i in range(1, 9):
  marks = int(input("Enter marks: "))
  if marks >= 35:
    passed = passed + 1
  if marks >= 75:
    distinction = distinction + 1

print("Passed:", passed)
print("Distinction:", distinction)
