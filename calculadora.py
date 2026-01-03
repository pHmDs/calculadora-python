def menu():
    print("\nCalculadora Simples")
    print("1 -> Adição")
    print("2 -> Subtração")
    print("3 -> Multiplicação")
    print("4 -> Divisão")
    print("0 ->  Sair")

def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Erro: Divisão por zero!"
    return a / b

while True: 
    menu()
    
    try: 
        escolha = int(input("Escolha uma opção: "))
        
        if escolha == 0:
            print("Saindo da calculadora.")
            break
        
        if escolha < 0 or escolha > 4:
            print("Opcão Inválida.")
            continue

        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
        
        if escolha == 1:
            print(f"\n Resultado: {somar(num1, num2)}")
        elif escolha == 2:
            print(f"\n Resultado: {subtrair(num1, num2)}")
        elif escolha == 3:
            print(f"\n Resultado: {multiplicar(num1, num2)}")
        elif escolha == 4:
            print(f"Resultado: {dividir(num1, num2)}")
    except ValueError:
        print("Entrada inválida. Por favor, insira números válidos.")