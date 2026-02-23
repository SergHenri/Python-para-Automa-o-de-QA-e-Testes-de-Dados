'''
Agora é sua vez! Crie uma nova classe chamada Pessoa com atributos como nome, 
idade e profissão. Adicione um método especial __str__ para imprimir 
uma representação em string da pessoa. Implemente também um método de 
instância chamado aniversario que aumenta a idade da pessoa em um ano. 
Por fim, adicione uma propriedade chamada saudacao que retorna uma mensagem 
de saudação personalizada com base na profissão da pessoa.

'''

class Pessoa:
    def __init__(self, nome, idade, profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao
        
    def __str__(self):
        return f'Nome: {self.nome}\nIdade: {self.idade}\nProfissão: {self.profissao}'
    
    def aniversario(self):
        self.idade += 1
        return f'Sua idade é de {self.idade} anos'
    
    @property
    def saudação(self):
        return f'Seja bem-vindo(a) {self.nome} ({self.profissao}), obrigado pelos serviços prestados!'
    
pessoa1 = Pessoa('João', 30, 'Bombeiro')
print(pessoa1.saudação)
print(pessoa1.aniversario())












