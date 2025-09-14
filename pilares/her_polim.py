# Herança
class Animal: 
    def __init__(self, nome):
        self.nome = nome

    def andar(self):
        print(f'O animal {self.nome} andou')
        return

    def emitir_som(self):
        pass

class Cachorro(Animal):
    def emitir_som(self):
        return 'Au, au'

class Gato(Animal):
    def emitir_som(self):
        return 'Miau!'

# emitir_som é polimorfismo

dog = Cachorro(nome='Rex')
cat = Gato(nome='Felix')

# Polimorfismo
animais = [dog, cat]
for animal in animais:
    print(f'{animal.nome} faz: {animal.emitir_som()}')