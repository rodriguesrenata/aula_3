import random

class Personagem:

    def __init__(self, nome, vida):
     self.nome = nome
     self.vida = vida

    def atacar(self):
       return 10

    def sofreu_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nome} sofreu {dano} de dano. Vida agora: {self.vida}")

    def estar_vivo(self):
        return self.vida > 0
    
    def aplicar_critico(self):
        return random.randint(30, 100)

       
personagem1 = Personagem("Guerreira", 100)
personagem2 = Personagem("Arqueira", 80)
personagem3 = Personagem("Bruxa", 80)

#personagem2.sofreu_dano(100)
#personagem1.atacar
#personagem1.sofreu_dano


class Guerreiro(Personagem):
   def __init__(self, nome, vida, força):
      super().__init__(nome, vida)
      self.força = força
      def atacar(self):
          print(f"{self.nome} ataca com espada")
          return self.força
      
class Mago(Personagem):
   def __init__(self, nome, vida, mana):
      super().__init__(nome, vida)
      self.mana = mana
      def atacar(self):
          if self.mana >= 10:
             self.mana -= 10
             print(f"{self.nome} lança magia! Mana restante: {self.mana} ")
             return 25
          else: print(f"{self.nome} usa ataque fraco! Mana insuficiente.")
          return 5

class Arqueiro(Personagem):
   def __init__(self, nome, vida, flecha):
      super().__init__(nome, vida)
      self.flecha = flecha
      def atacar(self):
         if self.flecha < 1:
            print(f"{self.nome} não tem flechas para atacar!")
            return 0
         else: 
            self.flecha -= 10
            print(f"{self.nome} possui {self.flecha} flechas!")
            return 10


def combate(personagem1, personagem2):
    turno = 1

    while personagem1.estar_vivo() and personagem2.estar_vivo():
        print(f"\n--- Turno {turno} ---")

        dano = personagem1.atacar()
        personagem2.sofreu_dano(dano)

        if not personagem2.estar_vivo():
            print(f"{personagem1.nome} venceu o combate!")
            break

        dano = personagem2.atacar()
        personagem1.sofreu_dano(dano)

        if not personagem1.estar_vivo():
            print(f"{personagem2.nome} venceu o combate!")
            break

        turno += 1

personagens = [
    Guerreiro("Thor", 100, 20),
    Mago("Merlin", 80, 30),
    Arqueiro("Legolas", 90, 5)
]
guerreiro = Guerreiro("Thor", 100, 20)
mago = Mago("Merlin", 80, 30)
arqueiro = Arqueiro("Legolas", 90, 5)

personagens = [guerreiro, mago, arqueiro]


combate (mago, guerreiro)






# Resumo da Aula — Programação Orientada a Objetos (POO)
# Herança
# Reutilização e especialização de código.
# Uma classe pode herdar atributos e métodos de outra.
# Subclasses
# Classes filhas que herdam da classe base.
# Podem ter atributos e métodos exclusivos.
# Sobrescrita (override)
# A subclasse pode reescrever um método da classe base.
# Mantém o mesmo nome do método, mas com comportamento diferente.
# Polimorfismo
# Mesma interface (ex: método atacar()),
# Comportamentos diferentes em cada classe.
# O Python decide qual método executar em tempo de execução.
# Mini-jogo (Combate)
# Aplicação prática de todos os conceitos estudados:
# herança
# subclasses
# sobrescrita
# polimorfismo
# Uso de funções, laços (while) e aleatoriedade (random).