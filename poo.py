# Classe
class Pessoa:
    # Definir atributos
    def __init__(self, nome, idade):
        # Atributos
        self.nome = nome
        self.idade = idade

    # Método
    def saudacao(self):
        return f'Olá, meu nome é {self.nome} e eu tenho {self.idade} anos.'

# Objetos
pessoa1 = Pessoa('Alice', 30)
#print(f"Nome: {pessoa1.nome}")
#print(f"Idade: {pessoa1.idade}")
mensagem = pessoa1.saudacao()
print(mensagem)

pessoa2 = Pessoa(nome='Rodrigo', idade=32)
mensagem = pessoa2.saudacao()
print(mensagem)