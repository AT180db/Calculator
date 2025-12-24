import math


def advanced_calculator():
    print("Продвинутый калькулятор")
    print("Доступные операции:")
    print("+  : сложение")
    print("-  : вычитание")
    print("*  : умножение")
    print("/  : деление")
    print("** : возведение в степень")
    print("sqrt : квадратный корень")
    print("sin : синус (в радианах)")
    print("cos : косинус (в радианах)")
    print("q  : выход")

    while True:
        try:
            operator = input("\nВведите оператор или 'q' для выхода: ")

            if operator.lower() == 'q':
                print("Выход из калькулятора")
                break


            if operator in ['sqrt', 'sin', 'cos']:
                num = float(input("Введите число: "))

                if operator == 'sqrt':
                    if num >= 0:
                        result = math.sqrt(num)
                        print(f"√{num} = {result}")
                    else:
                        print("Ошибка: нельзя извлечь корень из отрицательного числа")

                elif operator == 'sin':
                    result = math.sin(num)
                    print(f"sin({num}) = {result}")

                elif operator == 'cos':
                    result = math.cos(num)
                    print(f"cos({num}) = {result}")


            else:
                num1 = float(input("Введите первое число: "))
                num2 = float(input("Введите второе число: "))

                if operator == '+':
                    result = num1 + num2
                    print(f"{num1} + {num2} = {result}")

                elif operator == '-':
                    result = num1 - num2
                    print(f"{num1} - {num2} = {result}")

                elif operator == '*':
                    result = num1 * num2
                    print(f"{num1} * {num2} = {result}")

                elif operator == '/':
                    if num2 != 0:
                        result = num1 / num2
                        print(f"{num1} / {num2} = {result}")
                    else:
                        print("Ошибка: деление на ноль!")

                elif operator == '**':
                    result = num1 ** num2
                    print(f"{num1} ** {num2} = {result}")

                else:
                    print("Неверный оператор!")

        except ValueError:
            print("Ошибка: введите числовые значения!")
        except KeyboardInterrupt:
            print("\nВыход из калькулятора")
            break



if __name__ == "__main__":
    advanced_calculator()