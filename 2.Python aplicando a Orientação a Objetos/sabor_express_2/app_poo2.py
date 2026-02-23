from modelos.Restaurante import Restaurante

restaurante_1 = Restaurante('Sabor Express', 'Comida Caseira')
#restaurante_1.adicionar_avaliacao('João', 5)
#restaurante_1.adicionar_avaliacao('Maria', 4)
#restaurante_1.adicionar_avaliacao('Pedro', 5)
#restaurante_1.adicionar_avaliacao('Ana', 4)
restaurante_1.ativando_estado()


def main():
    Restaurante.listar_restaurante()


if __name__ == '__main__':
    main()

