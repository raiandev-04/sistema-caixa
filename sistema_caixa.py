
# ===== FUNÇÕES =====
# ----- TITULO -----
def exibir_titulo(msg):
    print('=' * len(msg))
    print(msg.center(10))
    print('=' * len(msg))

#----- SUBTITULO ------
def exibir_subtitulo(txt):
    print('-' * len(txt))
    print(txt)
    print('-' * len(txt))

#----- CADASTRO DE PRODUTOS ------
def cadastrar_produtos(tipos_produtos):
    produtos = []
    total_cadastrados = 0 

    for contador_produtos in range(tipos_produtos):#Estrutura repitção for pra cada contagem de produtos
        produto = {}
        produto['nome']= input("Informe o nome do produto: ")
        produto['preço'] = float(input("Informe o preço do produto: R$ "))
        produto['quantidade'] = int(input("Informe a quantidade do produto: "))
        produto['subtotal'] = produto['preço'] * produto['quantidade']
        total_cadastrados += produto['subtotal']
        produtos.append(produto)# O Dicionario é adicionada à lista de produtos
    return produtos, total_cadastrados

# ----- LISTA PRODUTOS -----
def listar_produtos(produtos):
    for numero, produto in enumerate(produtos, start=1):
        print(f'{numero} - {produto["nome"]}')

# ----- MENU -----
def menu_comprar(produtos, total_cadastrados):
  while True:
    menu= int(input('Digite uma opção:\n' \
    '1 - Finalizar compra\n' \
    '2 - Remover produto\n' \
    '3 - Ver quantidade de produtos cadastrados\n' \
    'Opção escolhida:'))
    
    if menu == 1:
        print('Compra finalizada')
        return total_cadastrados

    elif menu == 2:
        exibir_subtitulo('Produtos Cadastrados')
        listar_produtos(produtos)
        total_cadastrados = remover_produto(produtos, total_cadastrados)
        

    elif menu == 3:
        exibir_subtitulo('Produtos Cadastrados')
        listar_produtos(produtos)
        print(f'Você cadastrou: {len(produtos)} produtos')
        
    else:
        exibir_subtitulo('Produtos Cadastrados')
        print('Opção inválida!')

#----- REMOVE PRODUTO -----
def remover_produto(produtos, total_cadastrados):
    remover = int(input('Digite o número do produto que deseja remover: '))
    produto_removido = produtos.pop(remover - 1)
    total_cadastrados -= produto_removido['subtotal']
    print("-" * 35)
    print(f'{produto_removido["nome"]} foi removido.')
    print("-" * 35)
    return total_cadastrados


#Analisa os produtos da compra para identificar os maiores valores registrados
def calcular_estatisticas(produtos):
    subMaior = unidMaior = 0
    maiorSub = maiorUnid = ''
    for prod in produtos:
    #Compara os subtotais e guarda o produto com o maior valor
        if prod['subtotal'] > subMaior:
            subMaior = prod['subtotal']
            maiorSub = prod['nome']
        # Compara as quantidades e guarda o produto com mais unidades
        if prod['quantidade'] > unidMaior:
            unidMaior = prod['quantidade']
            maiorUnid = prod['nome']

    return maiorSub, subMaior, unidMaior, maiorUnid

#----- FORMA DE PAGAMENTO -----
def escolher_pagamento(total_cadastrados):
# Valores iniciais
    desconto = 0
    forma_pagamento = ""
    
    while True:

        opcao_pagamento = int(input(
            "\nEscolha a forma de pagamento:\n"
            "1 - PIX\n"
            "2 - Dinheiro\n"
            "3 - Cartão\n"
            "Opção: "
        ))

        if opcao_pagamento == 1:
            desconto = total_cadastrados * 0.10
            forma_pagamento = "PIX"
            break

        elif opcao_pagamento == 2:
            desconto = total_cadastrados * 0.05
            forma_pagamento = "Dinheiro"
            break

        elif opcao_pagamento == 3:
            forma_pagamento = "Cartão"
            break
        else:
            print('Operação invalida.')

    return desconto, forma_pagamento


#----- CALCULO DA CONTA -----
def processar_dinheiro(valor_final):
# ===== Valor pago e troco =====
    valor_pago = troco = 0


    while valor_pago < valor_final:
        valor_pago = float(input("Informe o valor pago: R$"))

        if valor_pago < valor_final:
            print("\nValor insuficiente para concluir a compra.")

    troco = valor_pago - valor_final
    return valor_pago, troco


#----- RECIBO -----
def gerar_recibo(produtos, nome_cliente, maiorSub,subMaior, maiorUnid, unidMaior, desconto, valor_final, valor_pago, troco, forma_pagamento, total_cadastrados):
    largura = 35

    print("\n" + "=" * largura)
    print("RECIBO".center(largura))
    print("=" * largura)

    print(f"Cliente: {nome_cliente}")
    print("=" * largura)

    for numero, produto in enumerate(produtos, start=1):

        print(f"PRODUTO {numero}".center(largura))
        print(f"Nome: {produto['nome']}")
        print(f"Preço Unitário: R$ {produto['preço']:.2f}")
        print(f"Quantidade: {produto['quantidade']}")
        print(f"Subtotal: R$ {produto['subtotal']:.2f}")
        print("-" * largura)

    print("RESUMO COMPRA".center(largura))

    print('-' * largura)
    print(f'Maior subtotal: {maiorSub} - R$ {subMaior:.2f}')
    print(f'Maior quantidade: {maiorUnid} - {unidMaior} Unidades')

    print('-' *  largura) 

    print(f"Total da compra:   R${total_cadastrados:.2f}")
    print(f"Forma Pagamento:   {forma_pagamento}")
    if forma_pagamento in ["PIX", "Dinheiro"]:
        print(f"Desconto:           R${desconto:.2f}")

    if forma_pagamento in ["PIX", "Cartão"]:
        print(f"Valor Final:        R${valor_final:.2f}")
    else:
        print(f'Valor Final:        R${valor_final:.2f}')
        print(f'Valor Pago:         R${valor_pago:.2f}')
        print(f"Troco:              R${troco:.2f}")


    print("=" * largura)
    print(f"Obrigado, {nome_cliente}.".center(largura))
    print("Volte sempre!".center(largura))
    print("=" * largura)

# ===== PROGRAMA PRINCIPAL =====
exibir_titulo('SISTEMA CAIXA')

nome_cliente = input("Informe seu nome: ")

print(f'Seja bem vindo Sr(a).{nome_cliente}.')


tipos_produtos = int(input('Quantos produtos diferentes serão cadastrados? '))

produtos, total_cadastrados = cadastrar_produtos(tipos_produtos)

total_cadastrados = menu_comprar(produtos, total_cadastrados)

maiorSub, subMaior, unidMaior, maiorUnid = calcular_estatisticas(produtos)

desconto, forma_pagamento = escolher_pagamento(total_cadastrados)

valor_final = total_cadastrados - desconto
valor_pago = troco = 0

if forma_pagamento == "Dinheiro":
    valor_pago, troco = processar_dinheiro(valor_final)
 
print(f'Esse foi o total do subtotal da compra:R${total_cadastrados}')

# ===== Impressão do recibo =====
gerar_recibo(produtos, nome_cliente, maiorSub,subMaior, maiorUnid, unidMaior, desconto, valor_final, valor_pago, troco, forma_pagamento, total_cadastrados)   


