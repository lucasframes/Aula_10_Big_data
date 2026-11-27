import random # numeros aleatorios
import subprocess #processo
from auxiliar.funcoes import dobro, triplo, quadrado





#def dobro(x):
#res = x * 2
#return res

#def triplo(x):
#res = x * 3
#return res

#def quadrado(x):
#res = x ** 2
#return res
    

subprocess.run('cls', shell=True)

valor = random.randint(1, 1000)
print(f'numero {valor}')

print("""
[2] - dobro
[3] - triplo
[4] - quadrado
""")

opcao = int(input('informe a opção: '))
match opcao:
    case 2:
        resultado = dobro(valor)
        #print(f'o dobro e {dobro_num}')

    case 3:
        resultado = triplo(valor)
        #print(f'o dobro e {triplo_num}')

    case 4:
        resultado = quadrado(valor)

    case _:
        print('opção invalida')

print(f'resultado: {resultado}')
