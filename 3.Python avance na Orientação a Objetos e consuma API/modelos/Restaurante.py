from modelos.Avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio
 
class Restaurante: 
    restaurantes = []
    
    def __init__(self, nome, categoria):
        self._nome = nome.title()
        self.categoria = categoria.upper()
        self._ativo = False
        self._avalacaoes = []
        self._cardapio = []
        Restaurante.restaurantes.append(self) 
         
    def __str__(self):
        return f'Nome: {self._nome}\n - Categoria: {self.categoria}\n - Ativo: {self._ativo}'
        
    @classmethod
    def listar_restaurante(cls):
        for restaurante in cls.restaurantes:
            print("-" * 30)
            print(f'Nome: {restaurante._nome}\n - Categoria: {restaurante.categoria}\n - Ativo: {restaurante.ativo}\n - Avaliação média: {restaurante.media_avaliacao}')
        print("-" * 30)
        
    @property
    def ativo(self):
        return '✅' if self._ativo else '❌'
        
    def ativando_estado(self):
        self._ativo = not self._ativo
    
    def desativando_estado(self):
        self._ativo = False


    def adicionar_avaliacao(self, cliente, nota):
        if nota >= 0 and nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self._avalacaoes.append(avaliacao)
        else:
            print("Nota inválida. A nota deve estar entre 0 e 5.")

    @property
    def media_avaliacao(self):
        if not self._avalacaoes:
            return 'Sem avaliações'
        somo_das_notas = sum(avaliacao._nota for avaliacao in self._avalacaoes)
        media = round(somo_das_notas / len(self._avalacaoes), 1)        
        return media
    
    def adicionar_item_cardapio(self, item):
        if isinstance(item, ItemCardapio):
            self._cardapio.append(item)

    @property
    def exibir_cardapio(self):
        print(f'Cardápio do {self._nome}\n')
        for i, item in enumerate(self._cardapio, start=1):
            if hasattr(item, '_descricao'):
                mensagem_prato = f'{i}. {item._nome} | Preço: R$ {item._preco:.2f} | Descrição: {item._descricao}'
                print(mensagem_prato)
            else:
                mengagem_bebida = f'{i}. {item._nome} | Preço: R$ {item._preco:.2f} | Volume: {item._volume}'
                print(mengagem_bebida)