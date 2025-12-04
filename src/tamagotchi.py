class Tamagotchi:
    def __init__(self, energiaMax: int, saciedadeMax: int, limpezaMax: int, idadeMax: int):
        self.energiaMax = energiaMax
        self.saciedadeMax = saciedadeMax
        self.limpezaMax = limpezaMax
        self.idadeMax = idadeMax

        self.energia = energiaMax
        self.saciedade = saciedadeMax
        self.limpeza = limpezaMax
        self.idade = 0
        self.diamantes = 0

        self.vivo = True

    # Getters
    
    def getEnergiaMax(self): return self.energiaMax
    def getSaciedadeMax(self): return self.saciedadeMax
    def getLimpezaMax(self): return self.limpezaMax
    def getIdadeMax(self): return self.idadeMax

    def getEnergiaAtual(self): return self.energia
    def getSaciedadeAtual(self): return self.saciedade
    def getLimpezaAtual(self): return self.limpeza
    def getIdadeAtual(self): return self.idade
    def getDiamantes(self): return self.diamantes

    def estaVivo(self): return self.vivo

    # Função para reduzir atributos
    def alterarAtributo(self, atributo, valor):
        if not self.vivo:
            print("O tamagotchi está morto. Não é possível realizar ações.")
            return

        novo_valor = getattr(self, atributo) + valor

        # Limitar entre 0 e o máximo
        maximo = getattr(self, atributo + "Max")
        novo_valor = min(novo_valor, maximo)
        novo_valor = max(novo_valor, 0)

        setattr(self, atributo, novo_valor)

        if novo_valor == 0:
            self.vivo = False
            print(f" O tamagotchi morreu por falta de {atributo}.")
    

    # Ações

    def brincar(self):
        if not self.vivo: return False
        print("Brincando...")
        self.alterarAtributo("energia", -2)
        self.alterarAtributo("saciedade", -1)
        self.alterarAtributo("limpeza", -3)
        if self.vivo:
            self.diamantes += 1
            self.idade += 1
        return True

    def comer(self):
        if not self.vivo: return False
        print("Comendo...")
        self.alterarAtributo("energia", -1)
        self.alterarAtributo("saciedade", +4)
        self.alterarAtributo("limpeza", -2)
        if self.vivo:
            self.idade += 1
        return True

    def dormir(self):
        if not self.vivo: return False

        if self.energiaMax - self.energia < 5:
            print("Ele não está cansado o suficiente!")
            return False

        print("Dormindo...")
        # Dorme até encher energia
        turnos = self.energiaMax - self.energia
        self.energia = self.energiaMax

        # +1 idade por turno dormido
        self.idade += turnos
        return True

    def banho(self):
        if not self.vivo: return False
        print(" Tomando banho...")
        self.alterarAtributo("energia", -3)
        self.alterarAtributo("saciedade", -1)
        self.alterarAtributo("limpeza", self.limpezaMax)  # até o máximo
        if self.vivo:
            self.idade += 2
        return True

    # Status formatado
    def __str__(self):
        return (f"Energia: {self.energia}/{self.energiaMax} | "
                f"Saciedade: {self.saciedade}/{self.saciedadeMax} | "
                f"Limpeza: {self.limpeza}/{self.limpezaMax} | "
                f"Idade: {self.idade}/{self.idadeMax} | "
                f"Diamantes: {self.diamantes} | "
                f"Vivo: {self.vivo}")
