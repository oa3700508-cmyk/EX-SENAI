class Produto:
    def __init__(self, nome, preço, estoque):
        self.__nome = nome
        self.__preço = preço
        self.__estoque = estoque

    def get_nome(self):
        return self.__nome

    def get_preço(self):
        return self.__preço

    def get_estoque(self):
        return self.__estoque

    def set_preço(self,valor):
          if valor >= 0:
              self.__preço = valor
          else:
              print("Preço não poder ser negativo. Operação ignorado")   
    
    def set_estoque(self,Vestoq):
        if Vestoq >= 0:
            self.__estoque = Vestoq
        else:
            print("Estoque não pode ser negativo. Operação ignorado")
    
    def set_nome(self,nome):
        if len(nome) >= 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome deve possuir de 2 a 100 Caracteres")
    
    def exibir(self):
        print(f"Nome  {self.__nome}")
        print(f"Preço: {self.__preço}")
        print(f"Estoque: {self.__estoque}")

from datetime import date
class ProdutoPerecivel(Produto): # herda de Produto
    
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade =  data_validade

    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):  # Valida o tipo   data = date true  12 = int true  
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date(aaaa,mm,dd)")    

    def esta_vencido(self):
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")
        if self.esta_vencido():
            print("PRODUTO VENCIDO!")
        else:
            print("Produto dentro do prazo")

pp1 = ProdutoPerecivel("Macarrão", 55, 10, date(2026,12,20))
pp1.exibir()

class produtoDuravel(Produto):
    def __init__(self, nome, preco, estoque,garantia_meses):
     super(). __init__(nome, preco, estoque)
     self.__garantia_meses = 0
     self.set_garantia_meses(garantia_meses)

    def get_garantia_meses(self):
        return self.__garantia_meses

    def set_garantia_meses(self, meses):
     if isinstance(meses, int) and meses >= 0:
        self.__garantia_meses = meses
     else:
        print("garantia_meses deve ser um número inteiro maior ou igual a 0.")

    def exibir(self):
        super().exibir()
        print(f"Garantia: {self.__garantia_meses} meses")

pp1 = ProdutoPerecivel("Arroz", 15, 10, date(2026, 11, 20))
pp1.exibir()

print("-" * 80) 

class ProdutoDigital(Produto):
    def __init__(self, nome, preco, estoque, formato, tamanho_mb):
        super().__init__(nome, preco, estoque)
        self.__formato = ""
        self.__tamanho_mb = 0
        self.set_formato(formato)
        self.set_tamanho_mb(tamanho_mb)

    # Getter e Setter para formato
    def get_formato(self):
        return self.__formato

    def set_formato(self, formato):
        if isinstance(formato, str) and len(formato.strip()) > 0:
            self.__formato = formato
        else:
            print("Erro: o formato deve ser uma string não vazia.")

    # Getter e Setter para tamanho_mb
    def get_tamanho_mb(self):
        return self.__tamanho_mb

    def set_tamanho_mb(self, tamanho_mb):
        if isinstance(tamanho_mb, (int, float)) and not isinstance(tamanho_mb, bool) and tamanho_mb > 0:
            self.__tamanho_mb = tamanho_mb
        else:
            print("Erro: o tamanho_mb deve ser um número maior que 0.")

    # Método exibir() sobrescrito
    def exibir(self):
        super().exibir()
        print(f"Formato: {self.__formato} | Tamanho: {self.__tamanho_mb} MB")

pd1 = ProdutoDigital("E-book", 49.90, 100, "PDF", 15.5)
pd2 = ProdutoDigital("Software", 120.00, 50, "EXE", 350)
pd3 = ProdutoDigital("Curso Online", 199.90, 200, "MP4", 2400)

pd1.exibir()
pd2.exibir()
pd3.exibir()