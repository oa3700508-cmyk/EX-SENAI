class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def exibir_detalhes(self):
        return f"Produto: {self.nome} | Preço: R$ {self.preco:.2f}"


class ProdutoAlimenticio(Produto):
    def __init__(self, nome, preco, calorias_por_porcao):
        # Chama o construtor da classe mãe (Produto)
        super().__init__(nome, preco)
        self.calorias_por_porcao = calorias_por_porcao

    def exibir_detalhes(self):
        detalhes_base = super().exibir_detalhes()
        return f"{detalhes_base} | Calorias: {self.calorias_por_porcao} kcal"


class ProdutoOrganico(ProdutoAlimenticio):
    def __init__(self, nome, preco, calorias_por_porcao, certificadora):
        # Chama o construtor da classe mãe (ProdutoAlimenticio)
        super().__init__(nome, preco, calorias_por_porcao)
        self.certificadora = certificadora

    def exibir_detalhes(self):
        detalhes_alimenticio = super().exibir_detalhes()
        return f"{detalhes_alimenticio} | Certificadora: {self.certificadora}"


# --- Testando a hierarquia ---
item_comum = Produto("Caderno", 15.90)
alimento = ProdutoAlimenticio("Biscoito Integral", 6.50, 120)
organico = ProdutoOrganico("Maçã Gala (1kg)", 12.00, 52, "IBD Certificações")

print(item_comum.exibir_detalhes())
print(alimento.exibir_detalhes())
print(organico.exibir_detalhes())