n = int(input("Enter number of entries: "))
positive_count = 0
negative_count = 0
positive_sum = 0
negative_sum = 0
for i in range(n):
    num = int(input("Enter number: "))
    if num > 0:
        positive_count += 1
        positive_sum += num

    elif num < 0:
        negative_count += 1
        negative_sum += num
print("Positive count:", positive_count)
print("Negative count:", negative_count)
print("Positive sum:", positive_sum)
print("Negative sum:", negative_sum)
print("Total entries:", n)