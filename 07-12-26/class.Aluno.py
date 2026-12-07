class Aluno:
    def __init__(self, nome, idade, peso_kg, mensalidade):
        self.__nome = ""
        self.__idade = 0
        self.__peso_kg = 0.0
        self.__mensalidade = 0.0

        self.set_nome(nome)
        self.set_idade(idade)
        self.set_peso_kg(peso_kg)
        self.set_mensalidade(mensalidade)

    # --- Getters ---
    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def get_peso_kg(self):
        return self.__peso_kg

    def get_mensalidade(self):
        return self.__mensalidade

    # --- Setters ---
    def set_nome(self, nome):
        if isinstance(nome, str) and 3 <= len(nome) <= 80:
            self.__nome = nome
        else:
            print("Erro: O nome deve ter entre 3 e 80 caracteres.")

    def set_idade(self, idade):
        if isinstance(idade, int) and 14 <= idade <= 80:
            self.__idade = idade
        else:
            print("Erro: A idade deve ser um inteiro entre 14 e 80.")

    def set_peso_kg(self, peso_kg):
        if peso_kg > 0:
            self.__peso_kg = float(peso_kg)
        else:
            print("Erro: O peso deve ser maior que 0.")

    def set_mensalidade(self, mensalidade):
        if mensalidade > 0:
            self.__mensalidade = float(mensalidade)
        else:
            print("Erro: A mensalidade deve ser maior que 0.")

    # --- Outros Métodos ---
    def aplicar_desconto(self, percentual):
        if 1 <= percentual <= 50:
            self.__mensalidade -= self.__mensalidade * (percentual / 100)
        else:
            print("Erro: O desconto deve estar entre 1% e 50%.")

    def exibir_ficha(self):
        print(f"Nome: {self.__nome}")
        print(f"Idade: {self.__idade} anos")
        print(f"Peso: {self.__peso_kg} kg")
        print(f"Mensalidade: R$ {self.__mensalidade:.2f}")


# Exemplo de uso
aluno = Aluno("Ana Silva", 22, 65.0, 100.0)
aluno.exibir_ficha()

print("\nAplicando 10% de desconto:")
aluno.aplicar_desconto(10)
aluno.exibir_ficha()