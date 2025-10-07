class Calculadora:
    # O construtor não precisa de atributos, pois os métodos farão o trabalho.
    def __init__(self):
        pass

    # Método para somar dois números.
    def somar(self, a, b):
        return a + b

    # Método para subtrair dois números.
    def subtrair(self, a, b):
        return a - b

# --- Uso do Objeto ---
print("\n--- Exercício 2: Calculadora ---")

# 1. Criação do Objeto
calc = Calculadora()

# 2. Chamada dos Métodos e impressão dos resultados
resultado_soma = calc.somar(15, 7)
resultado_subtracao = calc.subtrair(25, 8)

print(f"A soma de 15 + 7 é: {resultado_soma}")
print(f"A subtração de 25 - 8 é: {resultado_subtracao}")