class Comida:

    def __init__(self, nome, tipo, quantidade):
        self.nome = nome
        self.tipo = tipo
        self.quantidade = quantidade

    def fazer(self):
        print("Fazendo comida:")
        print(self.nome)

    def temperar(self):
        print("Temperando com:")
        print(self.nome)

    def comer(self):
        print("Comendo:")
        print(self.nome)


# Criando os objetos
comida1 = Comida("Yakisoba", "lanche", 1)
comida2 = Comida("Sal", "tempero", 2)
comida3 = Comida("Salsicha", "carne", 3)


# Chamando os métodos
comida1.fazer()
comida2.temperar()
comida3.comer()