# importando biblioteca
import random # numeros aleatorios
import subprocess #processo

def soma(x, y):
    res = x + y
    return res

def subtração(x, y):
    res = x - y
    return res

def multiplicação(x, y):
    res = x * y
    return res

def divisao(x,y):
    res = x / y
    return res

subprocess.run('cls', shell=True)
num1 = random.randint(10, 100)
num2 = random.randint(1,10 )
print(f'numero {num1} e numero {num2}')

print("""
[2] - soma
[3] - subtração
[4] - multiplicação
[5] - divisao
""")

opcao = int(input('informe a opção: '))
match opcao:
    case 2:
        resultado = soma(num1, num2)


    case 3:
        resultado = subtração(num1, num2)


    case 4:
        resultado = multiplicação(num1, num2)

    case 5:
        resultado = divisao(num1, num2)

    case _:
        print('opção invalida')

print(f'resultado: {resultado}')