class Lampada:
    def __init__(self, cor, watts):
        self.cor = cor
        self.watts = watts
        self.ligada = False
 
    def ligar(self):
        self.ligada = True
        print(f"Lâmpada {self.cor} ligada!")
 
    def desligar(self):
        self.ligada = False
        print(f"Lâmpada {self.cor} desligada!")
 
    def status(self):
        estado = "ligada" if self.ligada else "desligada"
        print(f"Lâmpada {self.cor} ({self.watts}W) está {estado}.")

lamp1 = Lampada("Branca",60)
lamp2 = Lampada("Amarela",40)

lamp1.ligar()
lamp2.desligar()
lamp1.status()
lamp2.status()

                