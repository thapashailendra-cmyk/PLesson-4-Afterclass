num = int(input("Enter a number: "))
digits = len(str(num))
original_num = num
sum = 0
while num > 0:
    digit = num % 10
    sum += digit ** digits
    num //= 10
if sum == original_num:
    print(original_num, "is an Armstrong Number")
else:
    print(original_num, "is not an Armstrong Number")