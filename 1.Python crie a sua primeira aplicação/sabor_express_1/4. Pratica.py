"""
1 - Crie um dicionário representando informações sobre uma pessoa, 
como nome, idade e cidade.
"""
pessoa = {
    'nome': 'João',
    'idade': 30,
    'cidade': 'São Paulo'
}

print(f'Funcionario {pessoa["nome"]} tem {pessoa["idade"]} anos e mora em {pessoa["cidade"]}.')

"""
2 - Utilizando o dicionário criado no item 1:
* Modifique o valor de um dos itens no dicionário (por exemplo, atualize a idade da pessoa);
* Adicione um campo de profissão para essa pessoa;
* Remova um item do dicionário.
"""

pessoa['idade'] = 31
pessoa['profissao'] = 'Engenheiro'
print(pessoa)
pessoa.pop('profissao')
print(pessoa)

"""
3 - Crie um dicionário que relacione os números de 1 a 5 aos seus respectivos quadrados.
"""
quadrados = {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
print(quadrados)


"""
4 - Crie um dicionário e verifique se uma chave específica existe dentro desse dicionário.
"""
esporte = {
    'futebol': 'esporte de campo',
    'basquete': 'esporte de quadra',
    'volei': 'esporte de quadra'
}

if 'futebol' in esporte:
    print("A chave 'futebol' existe no dicionário.")
else:
    print("A chave 'futebol' não existe no dicionário.")


"""
5 - Escreva um código que conte a frequência de cada palavra em uma 
frase utilizando um dicionário.
"""

lista_palavras = ['casa', 'carro', 'casa', 'bicicleta', 'carro', 'casa']
frequencia = {}

for palavra in lista_palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

print(frequencia)




















