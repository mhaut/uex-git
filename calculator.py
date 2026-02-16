# Custom function to read the two numbers.
def read_numbers():
    num1 = float(input('Inserte primer operando: '))
    num2 = float(input('Inserte segundo operando: '))
    return num1, num2

# Simple menu.
print('¡Bienvenido a la calculadora!')
print('Elija una operación:')
print('    1. Suma')
print('    2. Resta')
print('    3. Multiplicación')
print('    4. División')
print('    5. Salir')

# Main loop.
while True:

    choice = input('\nIntroduzca su elección (1-5): ')

    if choice in ('1', '2', '3', '4', '5'):
        if choice == '1':
            num1, num2 = read_numbers()
            result = num1 + num2
            print(f'Resultado: {result}')
        
        elif choice == '2':
            num1, num2 = read_numbers()
            result = num1 - num2
            print(f'Resultado: {result}')
        
        elif choice == '3':
            num1, num2 = read_numbers()
            result = num1 * num2
            print(f'Resultado: {result}')
        
        elif choice == '4':
            try:
                num1, num2 = read_numbers()
                result = num1 / num2
                print(f'Result: {result}')
            except ZeroDivisionError:
                print("Error: división por cero")
        
        elif choice == '5':
            break
    else:
        print('Entrada no válida')
