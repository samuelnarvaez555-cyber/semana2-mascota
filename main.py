class Mascota:
    def __init__(self, nombre, especie, energia):
        self.nombre = nombre
        self.especie = especie
        self.energia = energia

    def jugar(self):
        if self.energia >= 20:
            self.energia -= 20
            print(f"{self.nombre} ({self.especie}) jugó un rato. Energía actual: {self.energia}")
        else:
            print(f"{self.nombre} está muy cansado para jugar. Energía: {self.energia}")

    def alimentar(self):
        self.energia += 30
        print(f"{self.nombre} comió y recuperó energía. Energía actual: {self.energia}")


mascota1 = Mascota("Toby", "Perro", 50)
mascota2 = Mascota("Michi", "Gato", 15)

mascota1.jugar()
mascota1.alimentar()

mascota2.jugar()
mascota2.alimentar()
mascota2.jugar()