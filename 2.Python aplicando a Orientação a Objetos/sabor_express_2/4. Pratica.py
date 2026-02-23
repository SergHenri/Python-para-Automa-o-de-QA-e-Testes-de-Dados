from modelos.Livro import Livros

def main():
    
    livro1 = Livros('O Senhor dos Anéis', 'J.R.R. Tolkien', 1954)
    livro2 = Livros('1984', 'George Orwell', 1949)
    
    livroEmp = Livros('Dom Casmurro', 'Machado de Assis', 1899)
    print(f'Antes de empresar, validar se o livro está disponivel: {'Não Disponivel' if livroEmp.setdisponivel == False else 'Disponivel'}')
    livroEmp.emprestar()
    print(f'Após emprestar, validar se o livro está disponivel: {'Não Disponivel' if livroEmp.setdisponivel == False else 'Disponivel'}')
    
    Livros.livro = [livro1, livro2, livroEmp]
    resultAno = Livros.verificar_disponibilidade(1899)
    print(resultAno)
    
    
if __name__ == "__main__":
    main()















