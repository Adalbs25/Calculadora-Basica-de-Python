num1 = float(input("Digite seu numero 1: "))
num2 = float(input("Digite seu numero 2: "))
operação = input("Digite sua operação: ")

match operação:
    case "+":
        res = num1 + num2
    case "-":
        res = num1 - num2
    case "*":
        res = num1 * num2
    case "/":
        res = num1 / num2
print(f"O resultado é {res}")