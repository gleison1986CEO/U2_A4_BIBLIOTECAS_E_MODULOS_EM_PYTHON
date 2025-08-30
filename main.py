import matplotlib.pyplot as plt
from collections import Counter

class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade

    def __str__(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Gênero: {self.genero}, Quantidade: {self.quantidade}"

livros = []



def cadastrar_livro():
    titulo = input("Título: ")
    autor = input("Autor: ")
    genero = input("Gênero: ")
    try:
        quantidade = int(input("Disponível: "))
    except ValueError:
        print("Quantidade inválida. Use apenas números inteiros.")
        return
    livro = Livro(titulo, autor, genero, quantidade)
    livros.append(livro)
    print(f"\nLivro '{titulo}' cadastrado com sucesso!")

def listar_livros():
    if not livros:
        print("\nNenhum livro cadastrado.")
    else:
        print("\nLista de Livros:")
        for livro in livros:
            print(livro)

def buscar_livro():
    termo = input("Digite o título do livro para buscar: ").lower()
    encontrados = [livro for livro in livros if termo in livro.titulo.lower()]
    if encontrados:
        print("\nLivros encontrados:")
        for livro in encontrados:
            print(livro)
    else:
        print("\nNenhum livro encontrado com esse título.")



def gerar_grafico():
    if not livros:
        print("\nNenhum livro cadastrado para gerar gráfico.")
        return
    
    contador = Counter()
    for livro in livros:
        contador[livro.genero] += livro.quantidade

    generos = list(contador.keys())
    quantidades = list(contador.values())

    plt.figure(figsize=(8, 5))
    plt.bar(generos, quantidades, color='skyblue')
    plt.title('Quantidade de Livros por Gênero')
    plt.xlabel('Gênero')
    plt.ylabel('Quantidade')
    plt.tight_layout()
    plt.show()



def menu():
    while True:
        print("\n=== Sistema de Gerenciamento de Livros ===")
        print("1. Novo Livro")
        print("2. Listar todos os livros")
        print("3. Buscar")
        print("4. Gerar gráfico de livros")
        print("5. Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cadastrar_livro()
        elif escolha == '2':
            listar_livros()
        elif escolha == '3':
            buscar_livro()
        elif escolha == '4':
            gerar_grafico()
        elif escolha == '5':
            print("\nEncerrando o sistema!")
            break
        else:
            print("Opção inválida!")

# Executar o menu
if __name__ == '__main__':
    menu()
