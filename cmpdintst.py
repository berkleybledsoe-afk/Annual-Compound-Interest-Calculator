# Compound Interest Calculator

P = 0
r = 0
t = 0
n = 0
while P <= 0:
    P = float(input("Enter the initial amound ($): "))
    if P <= 0:
        print("The principle cannot be less than zero.")


while r <= 0:
    r = float(input("Enter the rate: "))
    if r<= 0:
        print("The rate cannot be less than zero.")
r = r/100


while t <= 0:
    t = int(input("Enter the amount of years: "))
    if t <= 0:
        print("The amount of years cannot be less than zero.")


while n <= 0:
    n = int(input("How many times is the interest compounded per a year?: "))
    if n <= 0:
        print("The interest cannot be compounded negative times.")


total = P*(1 + r/n)**(n*t)
total = round(total, 2)
print(f"Your total amount including compound interest is ${total}")
