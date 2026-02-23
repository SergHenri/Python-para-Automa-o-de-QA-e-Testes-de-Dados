import os
from unittest import case
from os import system

#----------LISTA-----------------
restaurante = [{'nome' : 'Sergius Italius', 'categoria' :'italiana', 'ativo' : False},
               {'nome' : 'Pizza ahora', 'categoria' : 'brasileira', 'ativo' : True},
               {'nome' : 'Sabor Express', 'categoria' : 'fast food', 'ativo' : False}
               ]
#---------------------------

def exibir_nome_progrma():
      """
      Exibe o nome do programa em formato ASCII art no terminal.

      Returns:
            None
      """
      print("""
█▀ ▄▀█ █▄▄ █▀█ █▀█   █▀▀ ▀▄▀ █▀█ █▀█ █▀▀ █▀ █▀
▄█ █▀█ █▄█ █▄█ █▀▄   ██▄ █░█ █▀▀ █▀▄ ██▄ ▄█ ▄█
            """)


def exibir_menu():
      """
      Exibe o menu principal com as opções disponíveis no sistema.

      Returns:
            None
      """
      print('1. Cadastrar restaurante')
      print('2. Listar restaurantes')
      print('3. Alternar estado do restaurante')
      print('4. Sair\n')


def finalizar_app():
      """
      Finaliza a execução da aplicação.

      Limpa a tela antes de encerrar o programa.

      Returns:
            None
      """
      limpezer_tela()
      print('Finalizando o app...')
      exit()


def opcao_invalida():
      """
      Trata entradas inválidas do usuário.

      Limpa a tela, exibe mensagem de erro
      e retorna ao menu principal.

      Returns:
            None
      """
      limpezer_tela()
      exibir_subtitulo('Opção inválida')
      retornar_menu()


def exibir_subtitulo(texto):
      """
      Exibe um subtítulo formatado com linhas decorativas.

      Args:
            texto (str): Texto que será exibido como subtítulo.

      Returns:
            None
      """
      linha = '*' * (len(texto))
      print(linha)
      print(texto)
      print(linha)


def cadatrar_novo_restaurante():
      """
      Cadastra um novo restaurante na lista global.

      Solicita ao usuário o nome e a categoria do restaurante,
      cria um dicionário com status inicial como inativo
      e adiciona à lista de restaurantes.

      Returns:
            None
      """
      limpezer_tela()
      exibir_subtitulo('Cadastrar novo restaurante')
      nome_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
      nome_categoria = input('Digite a categoria do restaurante: ')

      dados_restaurante = {
            'nome': nome_restaurante,
            'categoria': nome_categoria,
            'ativo': False
      }

      restaurante.append(dados_restaurante)

      print(f'O restaurante {nome_restaurante} foi cadastrado com sucesso!')
      retornar_menu()


def listar_restaurantes():
      """
      Lista todos os restaurantes cadastrados.

      Exibe nome, categoria e status (Ativado/Inativo).
      Caso não haja restaurantes cadastrados, informa ao usuário.

      Returns:
            None
      """
      limpezer_tela()
      exibir_subtitulo('Listar restaurantes')

      if len(restaurante) == 0:
            print('Nenhum restaurante cadastrado')
      else:
            print('Restaurantes cadastrados: \n')
            print(f'{"Nome".ljust(22)} | {"Categoria".ljust(20)} | {"Status"}')
            print('-' * 60)

            for rest in restaurante:
                  nome_restaurante = rest['nome']
                  categoria = rest['categoria']
                  ativo = 'Ativado' if rest['ativo'] else 'Inativo'

                  print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

      retornar_menu()


def limpezer_tela():
      """
      Limpa o terminal do sistema operacional Windows.

      Returns:
            None
      """
      os.system('cls')


def retornar_menu():
      """
      Aguarda o usuário pressionar Enter e retorna ao menu principal.

      Returns:
            None
      """
      input('\nAperte enter para voltar ao menu...')
      main()


def ativa_inativa_restaurante():
      """
      Alterna o status de ativação de um restaurante.

      Solicita o nome do restaurante e altera seu estado
      (ativo/inativo). Caso não seja encontrado, informa ao usuário.

      Returns:
            None
      """
      limpezer_tela()
      exibir_subtitulo('Alterando o estado do restaurante')

      selecionar_restaurante = input(
            'Digite o nome do restaurante que deseja ativar/inativar: '
      )

      restaurante_encontrado = False

      for rest in restaurante:
            if selecionar_restaurante == rest['nome']:
                  restaurante_encontrado = True
                  rest['ativo'] = not rest['ativo']

                  mensagem = (
                        f'O restaurante {selecionar_restaurante} foi ativado com sucesso!'
                        if rest['ativo']
                        else f'O restaurante {selecionar_restaurante} foi inativado com sucesso!'
                  )

                  print(mensagem)

      if not restaurante_encontrado:
            print(f'O restaurante {selecionar_restaurante} não foi encontrado.')

      retornar_menu()


def escolher_opcao():
      """
      Captura e processa a opção escolhida pelo usuário no menu principal.

      Direciona para a função correspondente ou trata
      entradas inválidas.

      Returns:
            None
      """
      try:
            opcao_escolha = int(input('Escolha uma opção: '))
            print(f'Voce escolheu a opção {opcao_escolha}')

            if opcao_escolha == 1:
                  cadatrar_novo_restaurante()
            elif opcao_escolha == 2:
                  listar_restaurantes()
            elif opcao_escolha == 3:
                  ativa_inativa_restaurante()
            elif opcao_escolha == 4:
                  finalizar_app()
            else:
                  opcao_invalida()

      except ValueError:
            opcao_invalida()


def main():
      """
      Função principal da aplicação.

      Limpa a tela, exibe o nome do programa,
      apresenta o menu e aguarda a escolha do usuário.

      Returns:
            None
      """
      os.system('cls')
      exibir_nome_progrma()
      exibir_menu()
      escolher_opcao()


if __name__ == '__main__':
      main()