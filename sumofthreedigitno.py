#We can use modulus (%) and floor division (//)
#456 // 100  = 4
#(456 // 10) % 10 = 5
#456 % 10 = 6
#4+5+6 = 15

num = int(input("Enter a three-digit number: "))

a = num // 100
b = (num // 10) % 10
c = num % 10

sum = a + b + c

print("Sum of digits =", sum)