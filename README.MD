# Sistema de Caixa em Python

Projeto desenvolvido durante meus estudos de Python com o objetivo de praticar, na prática, os principais fundamentos da linguagem.

A ideia começou como um caixa simples, com cadastro de um único produto, cálculo de subtotal e escolha da forma de pagamento. Com o avanço dos estudos, fui incrementando novas funcionalidades e aplicando novos conceitos conforme fui aprendendo.

Hoje o sistema já permite cadastrar vários produtos, armazenar os dados em uma lista de dicionários, remover itens antes de finalizar a compra, consultar a quantidade de produtos cadastrados, aplicar descontos, validar formas de pagamento, gerar estatísticas da compra e emitir um recibo ao final.

## Funcionalidades atuais

- Cadastro do nome do cliente
- Cadastro de vários produtos
- Cadastro de preço e quantidade de cada produto
- Cálculo automático do subtotal
- Soma automática do valor total da compra
- Armazenamento dos produtos em lista
- Armazenamento dos dados de cada produto em dicionário
- Menu antes da finalização da compra
- Remoção de produtos cadastrados
- Atualização automática do valor total após remover um produto
- Consulta da quantidade de produtos cadastrados
- Escolha da forma de pagamento
- Validação de opção inválida
- Desconto conforme a forma de pagamento
- Validação de valor insuficiente em pagamentos em dinheiro
- Cálculo automático do troco
- Geração de recibo com os produtos cadastrados
- Identificação do produto com maior subtotal
- Identificação do produto com maior quantidade de unidades
- Resumo estatístico da compra no recibo

## Formas de pagamento

O sistema trabalha atualmente com:

- PIX
- Dinheiro
- Cartão

As regras atuais são:

- PIX: 10% de desconto
- Dinheiro: 5% de desconto
- Cartão: sem desconto

No recibo, o sistema apresenta apenas as informações que fazem sentido para cada forma de pagamento.

Para PIX e cartão, é exibido o valor final da compra.

Para pagamentos em dinheiro, são exibidos:

- Valor final
- Valor pago
- Troco

## Menu da compra

Depois do cadastro dos produtos, o usuário pode escolher entre:

```text
1 - Finalizar compra
2 - Remover produto
3 - Ver quantidade de produtos cadastrados
```

Ao remover um produto, o sistema também atualiza automaticamente o valor total da compra, retirando o subtotal correspondente ao item removido.

### Remoção de produto

Os produtos cadastrados são exibidos de forma numerada utilizando `enumerate()`. O usuário escolhe o número correspondente e o item é removido da lista com `pop()`.

Exemplo:

```text
1 - Maçã
2 - Banana
3 - Laranja
```

Após a remoção, o subtotal daquele produto também é descontado do valor total da compra.

### Quantidade de produtos

O sistema também permite consultar quantos produtos diferentes ainda estão cadastrados na compra utilizando `len()`.

## Estrutura dos produtos

A lista principal é utilizada para armazenar todos os produtos:

```python
produtos = []
```

Atualmente, cada produto é representado por um dicionário contendo:

```text
nome
preço
quantidade
subtotal
```

Exemplo:

```python
{
    "nome": "Maçã",
    "preço": 5.00,
    "quantidade": 2,
    "subtotal": 10.00
}
```

Com vários produtos cadastrados, a estrutura fica semelhante a:

```python
[
    {
        "nome": "Maçã",
        "preço": 5.00,
        "quantidade": 2,
        "subtotal": 10.00
    },
    {
        "nome": "Banana",
        "preço": 3.00,
        "quantidade": 1,
        "subtotal": 3.00
    },
    {
        "nome": "Laranja",
        "preço": 4.00,
        "quantidade": 3,
        "subtotal": 12.00
    }
]
```

Durante o cadastro, uma cópia do dicionário de cada produto é adicionada à lista utilizando `copy()`.

Essa mudança deixou o acesso aos dados mais claro. Em vez de depender de posições numéricas, como acontecia anteriormente com as tuplas, cada informação passou a ser acessada pelo nome da sua chave.

## Resumo da compra

Depois que o usuário finaliza a revisão dos produtos, o sistema percorre a lista final da compra para identificar:

- Produto com maior subtotal
- Produto com maior quantidade de unidades

Essa análise é feita somente após possíveis remoções, garantindo que os dados apresentados correspondam aos produtos que realmente permaneceram na compra.

## Conceitos de Python praticados

Durante a evolução deste projeto foram utilizados:

- Variáveis
- `input()`
- `int()`
- `float()`
- Operadores matemáticos
- Acumuladores
- `if`
- `elif`
- `else`
- `for`
- `while`
- `while True`
- `break`
- Listas
- Tuplas
- Dicionários
- `append()`
- `pop()`
- `len()`
- `copy()`
- `range()`
- `enumerate()`
- Operador `in`
- Índices
- Chaves de dicionário
- F-strings
- Formatação de valores monetários
- Busca pelo maior valor em uma coleção
- Comparação de recordes com `if`
- Atualização de acumuladores
- Combinação de `for`, `while` e estruturas condicionais

## Uso do FOR

O `for` é utilizado no cadastro dos produtos.

O usuário informa quantos tipos diferentes deseja cadastrar e o programa repete o processo conforme essa quantidade.

Também é utilizado em outros pontos, como:

- exibição dos produtos disponíveis para remoção;
- análise dos produtos para identificar os maiores valores;
- impressão dos produtos no recibo;
- numeração dos itens com `enumerate()`.

## Uso do WHILE

O projeto possui diferentes usos de `while`.

### Menu principal da compra

O menu utiliza:

```python
while True:
```

Ele continua sendo exibido enquanto o usuário não escolher finalizar a compra.

### Forma de pagamento

Também é utilizado um `while True` para impedir que o sistema avance caso o usuário informe uma opção de pagamento inválida.

### Pagamento em dinheiro

Nesse caso, o `while` utiliza uma condição.

Enquanto o valor pago for menor que o valor final da compra, o sistema continua solicitando um novo valor.

### Estatísticas da compra

Nesta etapa foi adicionada uma análise dos produtos cadastrados utilizando estruturas de repetição e condicionais.

O sistema passou a identificar o produto com maior subtotal e o produto com maior quantidade de unidades, exibindo essas informações no resumo da compra.

## Evolução do projeto

O projeto foi sendo construído de forma incremental, acompanhando minha evolução nos estudos.

### Implementação de funções

Nesta etapa, o Sistema Caixa passou por uma refatoração, organizando o código em funções para melhorar sua legibilidade, manutenção e reutilização.

Foram implementadas **10 funções**, cada uma com uma responsabilidade específica:

| Função | Responsabilidade |
|---|---|
| `exibir_titulo()` | Exibe o título do sistema. |
| `exibir_subtitulo()` | Exibe subtítulos e separadores. |
| `cadastrar_produtos()` | Cadastra os produtos e calcula o total da compra. |
| `listar_produtos()` | Lista os produtos cadastrados. |
| `menu_comprar()` | Gerencia as opções disponíveis antes da finalização. |
| `remover_produto()` | Remove produtos e atualiza o valor total. |
| `calcular_estatisticas()` | Identifica os produtos com maior subtotal e quantidade. |
| `escolher_pagamento()` | Define a forma de pagamento e calcula os descontos. |
| `processar_dinheiro()` | Valida o pagamento em dinheiro e calcula o troco. |
| `gerar_recibo()` | Exibe o recibo completo da compra. |

**Conceitos praticados nesta etapa:**

- Criação e chamada de funções com `def`.
- Passagem de argumentos e parâmetros.
- Utilização de `return` para devolver resultados.
- Retorno de múltiplos valores.
- Organização da ordem de execução das funções.
- Separação das responsabilidades do código.
- Redução de repetições desnecessárias.

Com essa implementação, o programa principal passou a organizar a execução das funções, enquanto cada função ficou responsável por uma parte específica do sistema.

A refatoração manteve as funcionalidades existentes, tornando o código mais organizado e facilitando futuras melhorias.

### Primeira versão

- Cadastro de um produto
- Cálculo de subtotal
- Forma de pagamento
- Desconto
- Troco
- Recibo simples

### Implementação do FOR

- Cadastro de vários produtos
- Repetição automática do processo de cadastro
- Soma dos subtotais
- Exibição de vários produtos no recibo

### Implementação do WHILE

- Validação da forma de pagamento
- Repetição em caso de opção inválida
- Validação de pagamento insuficiente em dinheiro

### Implementação de tuplas

- Cada produto passou a ser representado por uma tupla
- Nome, preço, quantidade e subtotal ficaram agrupados em uma única estrutura

### Evolução com listas

- Lista utilizada para armazenar os produtos
- Uso de `append()` para adicionar produtos
- Uso de `len()` para consultar a quantidade cadastrada
- Uso de `pop()` para remover produtos
- Uso de índices para selecionar itens
- Atualização do valor total após uma remoção
- Criação de um menu para manipular a compra antes da finalização

### Implementação de dicionários

Com o avanço dos estudos, as tuplas utilizadas para representar cada produto foram substituídas por dicionários.

Cada produto passou a armazenar suas informações através de chaves como nome, preço, quantidade e subtotal.

Essa mudança tornou o código mais legível e facilitou a identificação das informações utilizadas em diferentes partes do sistema.

Também foi utilizado `copy()` para adicionar uma cópia de cada produto à lista principal.

### Estatísticas da compra

Foi adicionada uma análise dos produtos cadastrados utilizando estruturas de repetição e condicionais.

O sistema identifica o produto com maior subtotal e o produto com maior quantidade de unidades, exibindo essas informações no resumo da compra.

## Exemplo de fluxo

```text
=========================
      SISTEMA CAIXA
=========================

Informe seu nome: Raian

Quantos produtos diferentes serão cadastrados? 3

Informe o nome do produto: Maçã
Informe o preço do produto: R$ 5
Informe a quantidade do produto: 2

Informe o nome do produto: Banana
Informe o preço do produto: R$ 4
Informe a quantidade do produto: 1

Informe o nome do produto: Laranja
Informe o preço do produto: R$ 3
Informe a quantidade do produto: 3

Digite uma opção:

1 - Finalizar compra
2 - Remover produto
3 - Ver quantidade de produtos cadastrados
```

O usuário pode revisar a compra antes de seguir para o pagamento.

Depois disso, o sistema solicita a forma de pagamento, analisa os produtos da compra e gera o recibo final com um pequeno resumo estatístico.

## Próximas melhorias

O projeto continua aberto para evoluções conforme avanço nos estudos de Python.

Algumas melhorias que pretendo explorar futuramente:

- Validar números de produtos inexistentes na remoção
- Impedir cadastro de valores negativos
- Impedir quantidades inválidas
- Tratar entradas que não sejam números
- Permitir adicionar novos produtos pelo próprio menu
- Permitir realizar uma nova venda sem reiniciar o programa
- Criar histórico de vendas
- Salvar dados em arquivos
- Trabalhar com tratamento de erros
- Evoluir futuramente para banco de dados
- Criar uma interface para o sistema
- Permitir remover apenas algumas unidades de um produto sem excluir o item inteiro
- Atualizar automaticamente a quantidade e o subtotal após uma remoção parcial

## Objetivo do projeto

Este projeto não foi criado com a intenção de ser um sistema comercial completo.

O objetivo principal é servir como um projeto de aprendizado, onde consigo aplicar os conceitos estudados em uma situação prática e acompanhar minha própria evolução na linguagem Python.

Em vez de criar tudo de uma vez, estou desenvolvendo o sistema aos poucos, adicionando novas funcionalidades conforme aprendo novos conteúdos.

## Status

Projeto de estudos em desenvolvimento.

Atualmente já foram aplicados conceitos de:

```text
Variáveis
→ Condicionais
→ FOR
→ WHILE
→ Tuplas
→ Listas
→ Dicionários
→ Funçoes
```

Novas funcionalidades serão adicionadas conforme o avanço nos estudos de Python.