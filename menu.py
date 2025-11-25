import math
import random

def calculadora():
    print("\n--- Calculadora ---")
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    op = input("Digite a operação (+, -, *, /): ")
    if op == "+":
        print("Resultado:", a + b)
    elif op == "-":
        print("Resultado:", a - b)
    elif op == "*":
        print("Resultado:", a * b)
    elif op == "/":
        if b != 0:
            print("Resultado:", a / b)
        else:
            print("Erro: divisão por zero!")
    else:
        print("Operação inválida!")

def tipos_triangulo():
    print("\n--- Tipos de Triângulo ---")
    a = float(input("Digite o lado A: "))
    b = float(input("Digite o lado B: "))
    c = float(input("Digite o lado C: "))
    if a == b == c:
        print("Triângulo Equilátero")
    elif a == b or b == c or a == c:
        print("Triângulo Isósceles")
    else:
        print("Triângulo Escaleno")

def hipotenusa():
    print("\n--- Hipotenusa ---")
    cat1 = float(input("Digite o cateto 1: "))
    cat2 = float(input("Digite o cateto 2: "))
    h = math.sqrt(cat1**2 + cat2**2)
    print("Hipotenusa =", h)

def media_com_mencao():
    print("\n--- Média com Menção ---")
    n1 = float(input("Digite a nota 1: "))
    n2 = float(input("Digite a nota 2: "))
    media = (n1 + n2) / 2
    print("Média =", media)
    if media >= 9:
        print("Menção: Excelente")
    elif media >= 7:
        print("Menção: Bom")
    elif media >= 5:
        print("Menção: Regular")
    else:
        print("Menção: Insuficiente")

def tabuada():
    print("\n--- Tabuada ---")
    n = int(input("Digite um número: "))
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")

def equacao_segundo_grau():
    print("\n--- Equação do 2º Grau ---")
    a = float(input("Digite o valor de a: "))
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Não existem raízes reais.")
    elif delta == 0:
        x = -b / (2*a)
        print("Raiz única:", x)
    else:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print("Raízes:", x1, "e", x2)

def joguinho_adivinhacao():
    print("\n--- Joguinho de Adivinhação ---")
    numero = random.randint(1, 10)
    tentativa = int(input("Adivinhe o número entre 1 e 10: "))
    if tentativa == numero:
        print("Parabéns! Você acertou!")
    else:
        print(f"Errou! O número era {numero}.")

def nome_sobrenome():
    print("\n--- Nome e Sobrenome ---")
    nome = input("Digite seu nome: ")
    sobrenome = input("Digite seu sobrenome: ")
    print("Nome completo:", nome, sobrenome)

# Menu principal
while True:
    print("\n===== MENU =====")
    print("1 - Calculadora")
    print("2 - Tipos de Triângulo")
    print("3 - Hipotenusa")
    print("4 - Média com Menção")
    print("5 - Tabuada")
    print("6 - Equação do 2º Grau")
    print("7 - Joguinho de Adivinhação")
    print("8 - Nome e Sobrenome")
    print("9 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        calculadora()
    elif opcao == "2":
        tipos_triangulo()
    elif opcao == "3":
        hipotenusa()
    elif opcao == "4":
        media_com_mencao()
    elif opcao == "5":
        tabuada()
    elif opcao == "6":
        equacao_segundo_grau()
    elif opcao == "7":
        joguinho_adivinhacao()
    elif opcao == "8":
        nome_sobrenome()
    elif opcao == "9":
        print("Saindo... Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")
