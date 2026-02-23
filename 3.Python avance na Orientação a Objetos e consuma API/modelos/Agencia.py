from modelos.Banco import Banco

class Agencia(Banco):
    def __init__(self, nome, endereco, numero_agencia):
        super().__init__(nome, endereco)
        self.numero_agencia = numero_agencia