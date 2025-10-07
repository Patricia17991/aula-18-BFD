# =================================================================
# CLASSES (As mesmas de antes, com um novo método na ListaDeTarefas)
# =================================================================

class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluida = False

    def marcar_como_concluida(self):
        self.concluida = True
        print(f"\n-> Tarefa '{self.descricao}' marcada como CONCLUÍDA.")

    def __str__(self):
        status = "[X]" if self.concluida else "[ ]"
        return f"{status} {self.descricao}"

class ListaDeTarefas:
    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, descricao):
        nova_tarefa = Tarefa(descricao)
        self.tarefas.append(nova_tarefa)
        print(f"\n[SUCESSO] Tarefa adicionada: '{descricao}'")

    def listar_tarefas(self):
        if not self.tarefas:
            print("\n** A lista de tarefas está vazia! **")
            return

        print("\n--- SUA LISTA DE TAREFAS ---")
        for i, tarefa in enumerate(self.tarefas):
            # O índice 'i+1' é o número que o usuário verá
            print(f"{i+1}. {tarefa}")
        print("--------------------------")

    # NOVO MÉTODO 3: Remove uma tarefa pelo número de índice.
    def remover_tarefa(self, numero_tarefa):
        try:
            # Converte o número amigável do usuário (ex: 1, 2) para o índice Python (0, 1)
            indice = int(numero_tarefa) - 1

            # Verifica se o índice está dentro dos limites da lista
            if 0 <= indice < len(self.tarefas):
                # O método .pop(indice) remove o item e o retorna
                tarefa_removida = self.tarefas.pop(indice)
                print(f"\n[REMOVIDA] Tarefa '{tarefa_removida.descricao}' foi removida.")
            else:
                print("\n[ERRO] Número de tarefa inválido. Tente novamente.")

        except ValueError:
            print("\n[ERRO] Por favor, digite um número.")


# =================================================================
# FUNÇÃO PRINCIPAL INTERATIVA (Para o usuário digitar)
# =================================================================

def menu_principal():
    lista = ListaDeTarefas()
    print("Bem-vindo à sua To-Do List Interativa!")

    while True:
        print("\n--- OPÇÕES ---")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Marcar como concluída")
        print("4. Remover tarefa")
        print("5. Sair")
        
        escolha = input("Digite o número da sua escolha: ")

        if escolha == '1':
            descricao = input("Digite a descrição da nova tarefa: ")
            lista.adicionar_tarefa(descricao)

        elif escolha == '2':
            lista.listar_tarefas()

        elif escolha == '3':
            lista.listar_tarefas() # Mostra a lista antes de pedir o número
            if lista.tarefas:
                num_concluir = input("Digite o NÚMERO da tarefa para concluir: ")
                try:
                    indice = int(num_concluir) - 1
                    if 0 <= indice < len(lista.tarefas):
                        lista.tarefas[indice].marcar_como_concluida()
                    else:
                        print("\n[ERRO] Número de tarefa inválido.")
                except ValueError:
                    print("\n[ERRO] Por favor, digite um número válido.")


        elif escolha == '4':
            lista.listar_tarefas() # Mostra a lista antes de pedir o número
            if lista.tarefas:
                num_remover = input("Digite o NÚMERO da tarefa para remover: ")
                lista.remover_tarefa(num_remover)
        
        elif escolha == '5':
            print("\nObrigado por usar a To-Do List. Até logo!")
            break
        
        else:
            print("\n[AVISO] Opção inválida. Digite um número de 1 a 5.")

# =================================================================
# INÍCIO DO PROGRAMA
# =================================================================

# Chama a função que inicia o menu
menu_principal()