from modelos.Restaurante import Restaurante
from modelos.cardapio.Bebida import Bebida
from modelos.cardapio.Prato import Prato
from modelos.cardapio.item_cardapio import ItemCardapio

restaurante_1 = Restaurante('Sabor Express', 'Comida Caseira')

bebida_suco = Bebida('Suco de Laranja', 8.00, '300ml')
prato_paozinho = Prato('Pãozinho', 3.00, 'O melhor pão da cidade')
bebida_suco.aplicar_desconto()
prato_paozinho.aplicar_desconto() 

restaurante_1.adicionar_item_cardapio(prato_paozinho)
restaurante_1.adicionar_item_cardapio(bebida_suco)


def main():
    restaurante_1.exibir_cardapio

if __name__ == '__main__':
    main()

