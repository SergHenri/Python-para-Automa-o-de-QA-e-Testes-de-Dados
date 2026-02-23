'''Crie uma classe chamada Livro com um construtor que aceita os parâmetros titulo, autor e ano_publicacao. Inicie um atributo chamado disponivel como True por padrão.
'''

class Livros:
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = False
        
    '''Na classe Livro, adicione um método especial str que retorna uma mensagem formatada com o título, autor e ano de publicação do livro. Crie duas instâncias da classe Livro e imprima essas instâncias.
    ''' 
    def __str__(self):
        print(f'{'Título'.ljust(20)} | {'Autor'.ljust(20)} | Ano de Publicação')
        return f'{self.titulo.ljust(20)} | {self.autor.ljust(20)} | {self.ano_publicacao}'
    
    '''Adicione um método de instância chamado emprestar à classe Livro que define o atributo disponivel como False. Crie uma instância da classe, chame o método emprestar e imprima se o livro está disponível ou não.
    '''
    @property
    def setdisponivel(self):
        return self.disponivel
    
    
    def emprestar(self):
        self.disponivel = True
        
        
    '''Adicione um método estático chamado verificar_disponibilidade à classe Livro que recebe um ano como parâmetro e retorna uma lista dos livros disponíveis publicados nesse ano.
    '''
    @staticmethod
    def verificar_disponibilidade(ano):
        for livroAno in Livros.livro:
            if livroAno.ano_publicacao == ano and livroAno.disponivel == True:
                return f'O livro {livroAno.titulo} está disponível.'
        return 'Nenhum livro encontrado ou não disponível.'
        
    
    
