class Turma:
    def __init__(self, nome_turma):
        self.nome_turma = nome_turma
        self.alunos = []
        self.notas = []

    def adicionar_aluno(self, nome, nota):
        self.alunos.append(nome)
        self.notas.append(nota)

    def media_turma(self):
        if not self.notas:
            return 0.0
        return sum(self.notas) / len(self.notas)

    def melhor_aluno(self):
        if not self.notas:
            raise ValueError("A turma ainda não possui alunos.")
        maior_nota = max(self.notas)
        indice = self.notas.index(maior_nota)
        return self.alunos[indice]


    def exibir_turma(self):
        print(f"--- Turma: {self.nome_turma} ---")
        for aluno, nota in zip(self.alunos, self.notas):
            print(f"Aluno: {aluno} | Nota: {nota:.1f}")


# Exemplo de uso:
turma = Turma("3º Ano A")
turma.adicionar_aluno("Arthur", 8.5)
turma.adicionar_aluno("Beatriz", 9.2)
turma.adicionar_aluno("Luiz peida leite", 7.8)
turma.adicionar_aluno("Leandro cu de Barro",6.8)

turma.exibir_turma()
print(f"Média da turma: {turma.media_turma():.2f}")
print(f"Melhor aluno(a): {turma.melhor_aluno()}")