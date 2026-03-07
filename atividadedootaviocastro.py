class Celular:
    def __init__(self, modelo):
        self.modelo = modelo
        self.bateria = 100

    def Ligar(self):
        print("Ligando o celular...")
        print(self.modelo)

    def Desligar(self):
        print("Desligando o celular")

    def AbrirCamera(self):
        print("Abrindo camera")


celular1 = Celular("Samsung")
celular2 = Celular("iPhone")
celular3 = Celular("Motorola")
celular4 = Celular("Xiaomi")
celular5 = Celular("Nokia")

celular5.Ligar()