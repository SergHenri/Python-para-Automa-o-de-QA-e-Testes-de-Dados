import os


class Restaurante:
    """
    Representa um restaurante com nome, categoria e status.
    """

    def __init__(self, nome: str, categoria: str):
        self.nome = nome
        self.categoria = categoria
        self.ativo = False

    def alternar_status(self):
        """Alterna o status do restaurante."""
        self.ativo = not self.ativo

    def __str__(self):
        status = "Ativado" if self.ativo else "Inativo"
        return f"{self.nome.ljust(20)} | {self.categoria.ljust(20)} | {status}"


class SistemaRestaurante:
    """
    Sistema responsável por gerenciar os restaurantes.
    """

    def __init__(self):
        self.restaurantes = []

    def limpar_tela(self):
        os.system('cls')

    def exibir_menu(self):
        print("1. Cadastrar restaurante")
        print("2. Listar restaurantes")
        print("3. Alternar estado do restaurante")
        print("4. Sair\n")

    def cadastrar_restaurante(self):
        nome = input("Digite o nome do restaurante: ")
        categoria = input("Digite a categoria: ")

        novo = Restaurante(nome, categoria)
        self.restaurantes.append(novo)

        print(f"\nRestaurante {nome} cadastrado com sucesso!")

    def listar_restaurantes(self):
        if not self.restaurantes:
            print("Nenhum restaurante cadastrado.")
            return

        print(f'{"Nome".ljust(22)} | {"Categoria".ljust(20)} | Status')
        print("-" * 60)

        for restaurante in self.restaurantes:
            print(restaurante)

    def alternar_restaurante(self):
        nome = input("Digite o nome do restaurante: ")

        for restaurante in self.restaurantes:
            if restaurante.nome == nome:
                restaurante.alternar_status()
                print("Status alterado com sucesso!")
                return

        print("Restaurante não encontrado.")

    def executar(self):
        while True:
            self.limpar_tela()
            self.exibir_menu()

            try:
                opcao = int(input("Escolha uma opção: "))

                if opcao == 1:
                    self.cadastrar_restaurante()
                elif opcao == 2:
                    self.listar_restaurantes()
                elif opcao == 3:
                    self.alternar_restaurante()
                elif opcao == 4:
                    print("Finalizando sistema...")
                    break
                else:
                    print("Opção inválida!")

            except ValueError:
                print("Digite apenas números!")

            input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    sistema = SistemaRestaurante()
    sistema.executar()