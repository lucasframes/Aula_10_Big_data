def calcular_multa(peso):

    excesso = peso - 100
    multa = excesso * 4
    return multa

peso = float(input('Informe peso total de peixes: '))

if peso > 100:
    multa = calcular_multa(peso)

    print(f'valor da multa R$: {multa}')

else:
    print('sem multa')
    



