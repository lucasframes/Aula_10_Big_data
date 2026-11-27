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

Inf1 = float(input('Informe o primeiro numero: '))
Inf2 = float(input('Informe o segundo numero: '))

print("""
[2] - soma
[3] - subtração
[4] - multiplicação
[5] - divisao
""")

opcao = int(input('informe a opção: '))
match opcao:
    case 2:
        resultado = soma(Inf1, Inf2)


    case 3:
        resultado = subtração(Inf1, Inf2)


    case 4:
        resultado = multiplicação(Inf1, Inf2)

    case 5:
        resultado = divisao(Inf1, Inf2)

    case _:
        print('opção invalida')

print(f'resultado: {resultado}')


