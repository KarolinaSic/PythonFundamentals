string = input("Upisite brojeve: ")    # string = "3,9,13,4,42"

lst = string.split(',')

for i in range(len(lst)):
    lst[i] = str(int(lst[i]) ** 2)

strings = ",".join(lst)

print("Kvadrati brojeva su:",strings)    # strings = "9,81,169,16,1764"
