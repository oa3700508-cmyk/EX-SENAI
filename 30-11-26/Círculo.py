class Circulo:
    def __init__(self,raio):
        self.raio = raio

    def calcular_area(self):
        return 3.14 * self.raio ** 2

    def calcular_perimetro(self):
        return 2 * 3.14 * self.raio

    def exibir(self):
        print(f"Raio: {self.raio}")
        print(f"Area {self.calcular_area():.2f}")
        print(f"Perimetro {self.calcular_perimetro():.2f}")
        
c = Circulo(5)
c.exibir()