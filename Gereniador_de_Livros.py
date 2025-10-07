class Livro:
    # Método Construtor: Inicializa com título, autor e 'lido' como False.
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.lido = False  # Atributo booleano

    # Método para marcar o livro como lido.
    def marcar_como_lido(self):
        self.lido = True
        print(f"-> Status alterado: '{self.titulo}' agora está marcado como lido.")

    # Método para exibir o status do livro.
    def exibir_status(self):
        status = "lido" if {self.lido} else "pendente"
        print(f"O livro '{self.titulo}', de {self.autor}, está {status}.")

# --- Uso dos Objetos ---
print("--- Exercício 1: Livros ---")

# 1. Criação de Objetos
livro1 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry")
livro2 = Livro("1984", "George Orwell")

# 2. Chamada dos Métodos
livro1.exibir_status()
livro2.exibir_status()

# 3. Marcar um livro como lido e verificar o novo status
livro1.marcar_como_lido()
print("\nVerificando após marcar:")
livro1.exibir_status()
livro2.exibir_status()