'''Implemente uma classe chamada Carro com os atributos básicos, como modelo, cor e ano. Crie uma instância dessa classe e atribua valores aos seus atributos.
'''
class Carro:
    def __init__(self, modelo, cor, ano):
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        
corro1 = Carro("Fusca", "Azul", 1980)
corro2 = Carro("Gol", "Preto", 2010)

'''Crie uma classe chamada Restaurante com os atributos nome, categoria, ativo e crie mais 2 atributos. Instancie um restaurante e atribua valores aos seus atributos.
'''
'''Modifique a classe Restaurante adicionando um construtor que aceita nome e categoria como parâmetros e inicia ativo como False por padrão. Crie uma instância utilizando o construtor.
'''
class Restaurante:
    def __init__(self, nome, categoria, avaliacao, origem):
        self.nome = nome
        self.categoria = categoria
        self.ativo = False
        self.avaliacao = avaliacao
        self.origem = origem
        
    def __str__(self):
            return f"Restaurante: {self.nome}, Categoria: {self.categoria}, Ativo: {self.ativo}, Avaliação: {self.avaliacao}, Origem: {self.origem}"
        
restaurante1 = Restaurante("Sabor Express", "Fast Food", 4.5, "Brasil")
restaurante2 = Restaurante("Pizza Mania", "Pizzaria", 4.0, "Itália")

print(restaurante1)
print(restaurante2)

























