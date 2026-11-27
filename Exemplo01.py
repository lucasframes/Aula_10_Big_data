def calcula_bonus(v, s):
    b = v * 0.10
    s = s + b 
    return b, s


# Inicio Do codigo
META = 12000

venda = float(input('Informe a venda do vendedor: '))
salario = float(input('Informe o salario: '))

if venda >= META:
    # Chama a Fuunção p? bonus de 10%
    bonus, novo_salario = calcula_bonus(venda, salario)
    print(f'\nvalor do bonus R$ {bonus}')
    print(f'salario com bonus R$ {novo_salario}')

else:
    print('sem bonus')
    print(f'salario: R$ {salario}')

