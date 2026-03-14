name = input("Введіть ваше ім'я: ")
age = int(input("Введіть ваш вік: "))
print(f"Привіт {name}, тобі {age}!")



age_2 = int(input("Скільки вам років? "))
if age_2 >= 18:
    print("Вхід дозволено!")
else:
    print("Вхід заборонено!")



import random

secret_number = random.randint(1, 10)
attempts = 3

print("Я загадав число від 1 до 10. У тебе 3 спроби!")

for i in range(attempts):
    guess = int(input(f"Спроба {i+1}: "))
    if guess == secret_number:
        print("Ти вгадав!")
        break
    elif guess > secret_number:
        print("Менше")
    else:
        print("Більше")
else:
    print(f"Cпроби закінчилися. Я загадав {secret_number}.")



start = int(input("Введіть 'з': "))
end = int(input("Введіть 'по': "))

for i in range(start, end + 1):
    print(i, end=" ")



n = int(input("Введіть n: "))
for i in range(n, 0, -1):
    if i % 2 == 0:
        print(i, end=" ")



n_2 = int(input("Введіть число n: "))
factorial = 1
for i in range(1, n_2 + 1):
    factorial *= i
print(f"Факторіал {n_2} = {factorial}")



score = int(input("Введіть кількість балів (0-100): "))

if 0 <= score <= 49:
    print("незадовільно")
elif 50 <= score <= 69:
    print("задовільно")
elif 70 <= score <= 89:
    print("добре")
elif 90 <= score <= 100:
    print("відмінно")



a = float(input("Введіть число a: "))
b = float(input("Введіть число b: "))
d = input("Оберіть дію (+, -, *, /): ")

if d == "+":
    print(f"Результат: {a + b}")
elif d == "-":
    print(f"Результат: {a - b}")
elif d == "*":
    print(f"Результат: {a * b}")
elif d == "/":
    if b == 0:
        print("Ділення на нуль!")
    else:
        print(f"Результат: {a / b}")