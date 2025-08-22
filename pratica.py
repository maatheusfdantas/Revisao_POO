class Boneca:
    def __init__(self, modelo, marca, preco, material):
        self.modelo = modelo
        self.marca = marca
        self.__preco = preco
        self.__material = material

    def __str__(self):
        return  f" - O modelo é: {self.modelo} \n - A marca da boneca é: {self.marca} \n - Seu material: {self.__material} \n - Preço: {self.__preco}"


Boneca_1 = Boneca("RainBow", "Babby Alive", 170, "Resina")
print("\n=-=-=-=-=-=-=-=-=-=- Aqui está as informações da Boneca -=-=-=-=-=-=-=-=-=-=")
print(Boneca_1,"\n")

Boneca_2 = Boneca("Bonecas Mini", "Mattel", 230, "Plástico")
print("=-=-=-=-=-=-=-=-=-=- Aqui está as informações da Boneca -=-=-=-=-=-=-=-=-=-=")
print(Boneca_2)

