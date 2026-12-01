class Circulo:
    def __init__(self,raio):
        self.raio = raio

    def calcular_area(self):
        self.area = 3.14 * self.raio ** 2
        return 3.14 * self.raio ** 2
    
    def calcular_perimetro(self):
        return 2 * 3.14 * self.raio

    def exibir(self):
        print("Dados do círculo: ")
        print(f"Raio: {self.raio}")
        print(f"Area {self.calcular_area():.2f}")
        print(f"Perimetro {self.calcular_perimetro():.2f}")
        
c = Circulo(10)
c.calcular_area()
c.exibir()
