valor = float(input('Informe o valor: '))
print('''
FORMAS DE PAGAMENTO:
1 - PIX (12% de desconto)
2 - DÉBITO (8% de desconto)
3 - CRÉDITO (5% de desconto)
4 - DINHEIRO (15% de desconto)
''')

opcao = int(input('\nInforme a opção: '))
desconto = 0
operacao = True

match opcao:
    case 1:
        print('-----Pagamento em PIX-----')
        desconto = valor * 0.12
    case 2:
        print('-----Pagamento em DÉBITO-----')
        desconto = valor * 0.08
    case 3:
        print('-----Pagamento em CRÉDITO-----')
        desconto = valor * 0.05
    case 4:
        print('-----Pagamento em DINHEIRO-----')
        desconto = valor * 0.15
    case _:
        operacao = False
        print('Opção Inválida')

#if desconto != 0:
#if operacao == True:
if opcao in [1, 2, 3, 4]:
    valor_final = valor - desconto
    print(f'Preço normal: R$ {valor:.2f}')
    print(f'Valor do Desconto: R$ {desconto:.2f}')
    print(f'Total a Pagar: R$ {valor_final:.2f}')
else:
    print('Escolha uma opção válida')
