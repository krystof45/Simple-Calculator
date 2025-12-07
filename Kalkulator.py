def add(num_a, num_b):
    """Funktcion use to adding two numbers"""
    res = num_a + num_b
    return res


def subtract(num_a, num_b):
    """Funcion use to subtract two numbers"""
    res = num_a - num_b
    return res


def multiply(num_a, num_b):
    """Funcion use to multiply two numbers"""
    res = num_a * num_b
    return res


def divide(num_a, num_b):
    """Funcion use to divide two numbers"""
    res = num_a / num_b
    return res


def show_history():
    """Funcion use to show history of calculator"""
    with open("history.log", "r") as log:
        print("Historia działań:")
        print(log.read())


while True:
    user_input = input("Podaj działanie do obliczeń lub 'exit'  wyjść lub history by wyświetlić historię: ")
    if user_input.lower() == "exit":
        break
    if user_input.lower() == "history":
        show_history()
        continue
    li = []
    op = ""
    for each in user_input:
        if each == "+":
            op_num = 1
            op = "+"
            li = user_input.split("+")
        elif each == "-":
            op_num = 2
            op = "-"
            li = user_input.split("-")
        elif each == "*":
            op_num = 3
            op = "*"
            li = user_input.split("*")
        elif each == "/":
            op_num = 4
            op = "/"
            li = user_input.split("/")
    num_a = li[0]
    num_b = li[1]
    if op != "+" and op != "-" and op != "*" and op != "/":
        print("Błędne dane")
        continue

    try:
        num_a = float(num_a)
        num_b = float(num_b)
    except ValueError:
        print("Błędne dane")
        continue
    if num_b == 0 and op_num == 4:
        print("Nie można dzielić pezez zero")
        continue

    # functions = ["", add(num_a, num_b), subtract(num_a, num_b),
    # multiply(num_a, num_b), divide(num_a, num_b)]

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }

    result = operations[op](num_a, num_b)

    print(num_a, op, num_b, " = ", result)

    with open("history.log", "a") as log:
        log.write(f"{num_a} {op} {num_b} = {result}\n")

    show_history()
