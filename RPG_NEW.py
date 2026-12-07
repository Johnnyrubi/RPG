import random
from abc import ABC, abstractmethod


CUSTOS = {
    1: 0,
    2: 10,
    3: 20
}

NIVEIS = {
    1: 1.0,
    2: 1.35,
    3: 1.7
}

NOMES_ACOES = {
    1: "Normal",
    2: "Especial",
    3: "Supremo"
}

RACAS = ["Humano", "Orc", "Elfo", "Anão"]

CLASSES = ["Guerreiro", "Paladino", "Caçador", "Mago"]


class InterfaceCombate(ABC):

    @abstractmethod
    def executar_ataque(self, opcao):
        pass

    @abstractmethod
    def executar_defesa(self, tipo_dano, opcao):
        pass


class Atributos:

    def __init__(self, ataque, magia, defesa, defesa_magica):
        self.__valores = {
            "ataque": ataque,
            "magia": magia,
            "defesa": defesa,
            "defesa_magica": defesa_magica
        }

    def consultar(self, atributo):
        return self.__valores[atributo]

    def alterar(self, atributo, valor):
        self.__valores[atributo] = valor



class Personagem(InterfaceCombate, ABC):

    def __init__(self, nome, raca, classe, atributos):
        self.nome = nome
        self.raca = raca
        self.classe = classe

        self.atributos = atributos

        self.vida_maxima = random.randint(120, 200)
        self.vida = self.vida_maxima

        self.energia_maxima = 100
        self.energia_inicial = random.randint(60, 100)
        self.energia = self.energia_inicial

    @property
    @abstractmethod
    def tipo_dano(self):
        pass

    def recuperar_energia(self):
        self.energia = min(100, self.energia + 5)

    def restaurar(self):
        print(f"\nRestaurando {self.nome}")
        print(f"Vida máxima: {self.vida_maxima}")

        self.vida = self.vida_maxima
        self.energia = self.energia_inicial

        print(f"Vida restaurada: {self.vida}")
        self.vida = self.vida_maxima
        self.energia = self.energia_inicial

    def gastar_energia(self, quantidade):
        if self.energia - quantidade < 30:
            return False

        self.energia -= quantidade
        return True

    def executar_ataque(self, opcao):

        atributo = self.atributos.consultar(self.tipo_dano)

        nivel = NIVEIS[opcao]

        forca_minima = max(1, int(atributo * 0.7))
        forca_maxima = atributo

        forca = random.randint(forca_minima, forca_maxima)

        dano = int(forca * nivel)

        return dano

    def executar_defesa(self, tipo_dano, opcao):

        if tipo_dano == "ataque":
            atributo = self.atributos.consultar("defesa")
        else:
            atributo = self.atributos.consultar("defesa_magica")

        nivel = NIVEIS[opcao]

        defesa_minima = int(atributo * 0.7)
        defesa = random.randint(defesa_minima, atributo)

        percentual = min(70, int(defesa * nivel))

        return percentual

    def mostrar_status(self):

        print("\n========== STATUS ==========")
        print(f"Nome: {self.nome}")
        print(f"Raça: {self.raca}")
        print(f"Classe: {self.classe}")
        print(f"Vida: {self.vida}/{self.vida_maxima}")
        print(f"Energia: {self.energia}/{self.energia_maxima}")

        print("\nAtributos:")
        print(f"Ataque físico: {self.atributos.consultar('ataque')}")
        print(f"Magia: {self.atributos.consultar('magia')}")
        print(f"Defesa física: {self.atributos.consultar('defesa')}%")
        print(f"Defesa mágica: {self.atributos.consultar('defesa_magica')}%")

        print("============================")




class Guerreiro(Personagem):

    @property
    def tipo_dano(self):
        return "ataque"


class Cacador(Personagem):

    @property
    def tipo_dano(self):
        return "ataque"


class Paladino(Personagem):

    @property
    def tipo_dano(self):
        return "magia"


class Mago(Personagem):

    @property
    def tipo_dano(self):
        return "magia"




class CriadorPersonagem:

    def criar(self, nome, raca, classe):


        configuracoes = {
            "Guerreiro": {
                "ataque": (50, 60),
                "magia": (0, 0),
                "defesa": (20, 60),
                "defesa_magica": (5, 30)
            },
            "Caçador": {
                "ataque": (65, 90),
                "magia": (0, 0),
                "defesa": (10, 40),
                "defesa_magica": (10, 35)
            },
            "Paladino": {
                "ataque": (0, 0),
                "magia": (30, 50),
                "defesa": (25, 50),
                "defesa_magica": (30, 55)
            },
            "Mago": {
                "ataque": (0, 0),
                "magia": (75, 100),
                "defesa": (10, 25),
                "defesa_magica": (20, 50)
            }
        }



        bonus_racas = {
            "Humano": {
                "ataque": 0,
                "magia": 0,
                "defesa": 5,
                "defesa_magica": 5
            },
            "Orc": {
                "ataque": 10,
                "magia": -5,
                "defesa": 5,
                "defesa_magica": -5
            },
            "Elfo": {
                "ataque": -5,
                "magia": 10,
                "defesa": -5,
                "defesa_magica": 10
            },
            "Anão": {
                "ataque": 5,
                "magia": -5,
                "defesa": 10,
                "defesa_magica": 5
            }
        }

        config = configuracoes[classe]
        bonus = bonus_racas[raca]

        valores = {}

        for atributo in config:

            minimo, maximo = config[atributo]

            valor = random.randint(minimo, maximo)
            valor += bonus[atributo]

            if atributo in ["ataque", "magia"]:
                valor = max(0, min(100, valor))
            else:
                valor = max(0, min(70, valor))

            valores[atributo] = valor


        if classe in ["Guerreiro", "Caçador"]:
            valores["magia"] = 0

        if classe in ["Paladino", "Mago"]:
            valores["ataque"] = 0

        atributos = Atributos(
            valores["ataque"],
            valores["magia"],
            valores["defesa"],
            valores["defesa_magica"]
        )

        classes_personagem = {
            "Guerreiro": Guerreiro,
            "Paladino": Paladino,
            "Caçador": Cacador,
            "Mago": Mago
        }

        classe_personagem = classes_personagem[classe]

        return classe_personagem(nome, raca, classe, atributos)



class Batalha:

    def __init__(self, jogador, computador):
        self.jogador = jogador
        self.computador = computador

    def escolher_acao_usuario(self, personagem, tipo):

        while True:

            print(f"\nEscolha sua {tipo}:")
            print("1 - Normal (sem custo de energia)")
            print("2 - Especial (10 de energia)")
            print("3 - Supremo (20 de energia)")

            try:
                opcao = int(input("Opção: "))

                if opcao not in [1, 2, 3]:
                    print("Opção inválida.")
                    continue

                custo = CUSTOS[opcao]

                if personagem.energia - custo < 30:
                    print("Energia insuficiente para essa habilidade.")
                    continue

                if custo > 0:
                    personagem.gastar_energia(custo)

                return opcao

            except ValueError:
                print("Digite um número válido.")

    def escolher_acao_computador(self, personagem):

        opcoes_disponiveis = [
            opcao for opcao in [1, 2, 3]
            if personagem.energia - CUSTOS[opcao] >= 30
        ]

        opcao = random.choice(opcoes_disponiveis)

        custo = CUSTOS[opcao]

        if custo > 0:
            personagem.gastar_energia(custo)

        return opcao

    def aplicar_dano(self, atacante, defensor, ataque, defesa):

        dano_final = int(ataque * (1 - defesa / 100))

        defensor.vida = max(0, defensor.vida - dano_final)

        print(f"\n{atacante.nome} causou {ataque} de dano.")
        print(f"{defensor.nome} bloqueou {defesa}% do dano.")
        print(f"Dano recebido: {dano_final}")
        print(f"Vida de {defensor.nome}: {defensor.vida}/{defensor.vida_maxima}")

    def turno_usuario(self):

        print(f"\n--- ATAQUE DE {self.jogador.nome} ---")

        opcao_ataque = self.escolher_acao_usuario(
            self.jogador, "ataque"
        )

        ataque = self.jogador.executar_ataque(opcao_ataque)

        print(
            f"\nO computador escolheu sua defesa automaticamente."
        )

        opcao_defesa = self.escolher_acao_computador(self.computador)

        defesa = self.computador.executar_defesa(
            self.jogador.tipo_dano,
            opcao_defesa
        )

        print(
            f"{self.computador.nome} utilizou defesa "
            f"{NOMES_ACOES[opcao_defesa]}."
        )

        self.aplicar_dano(
            self.jogador,
            self.computador,
            ataque,
            defesa
        )

    def turno_computador(self):

        print(f"\n--- ATAQUE DE {self.computador.nome} ---")

        opcao_ataque = self.escolher_acao_computador(self.computador)

        ataque = self.computador.executar_ataque(opcao_ataque)

        print(
            f"{self.computador.nome} escolheu "
            f"ataque {NOMES_ACOES[opcao_ataque]}."
        )

        opcao_defesa = self.escolher_acao_usuario(
            self.jogador, "defesa"
        )

        defesa = self.jogador.executar_defesa(
            self.computador.tipo_dano,
            opcao_defesa
        )

        self.aplicar_dano(
            self.computador,
            self.jogador,
            ataque,
            defesa
        )

    def iniciar(self):

        self.jogador.restaurar()
        self.computador.restaurar()

        print("\n========== INICIO DA BATALHA ==========")
        print(f"{self.jogador.nome} VS {self.computador.nome}")

        rodada = 1

        while self.jogador.vida > 0 and self.computador.vida > 0:

            print(f"\n========== RODADA {rodada} ==========")

            self.turno_usuario()

            if self.computador.vida <= 0:
                break

            self.turno_computador()

            if self.jogador.vida <= 0:
                break

            self.jogador.recuperar_energia()
            self.computador.recuperar_energia()

            print("\nEnergia recuperada: +5 para cada personagem.")
            print(
                f"{self.jogador.nome}: {self.jogador.energia}/100"
            )
            print(
                f"{self.computador.nome}: {self.computador.energia}/100"
            )

            rodada += 1

        print("\n========== RESULTADO ==========")

        if self.jogador.vida > 0:
            print(f"VENCEDOR: {self.jogador.nome}")
            print(f"PERDEDOR: {self.computador.nome}")
        else:
            print(f"VENCEDOR: {self.computador.nome}")
            print(f"PERDEDOR: {self.jogador.nome}")
        self.jogador.restaurar()
        self.computador.restaurar()
        print("================================")



class JogoRPG:

    def __init__(self):
        self.personagens = []
        self.criador = CriadorPersonagem()

    def criar_personagem(self):

        print("\n========== CRIAR PERSONAGEM ==========")

        nome = input("Nome do personagem: ").strip()

        if not nome:
            print("O nome não pode ficar vazio.")
            return

        print("\nRaças:")

        for i, raca in enumerate(RACAS, 1):
            print(f"{i} - {raca}")

        try:
            opcao_raca = int(input("Escolha a raça: "))

            if opcao_raca not in range(1, 5):
                print("Raça inválida.")
                return

            raca = RACAS[opcao_raca - 1]

            print("\nClasses:")

            for i, classe in enumerate(CLASSES, 1):
                print(f"{i} - {classe}")

            opcao_classe = int(input("Escolha a classe: "))

            if opcao_classe not in range(1, 5):
                print("Classe inválida.")
                return

            classe = CLASSES[opcao_classe - 1]

            personagem = self.criador.criar(
                nome, raca, classe
            )

            self.personagens.append(personagem)

            print(f"\nPersonagem {nome} criado com sucesso!")

            personagem.mostrar_status()

        except ValueError:
            print("Digite uma opção numérica válida.")

    def escolher_personagem(self):

        if not self.personagens:
            print("\nNenhum personagem foi criado.")
            return None

        print("\n========== PERSONAGENS ==========")

        for i, personagem in enumerate(self.personagens, 1):
            print(
                f"{i} - {personagem.nome} "
                f"({personagem.raca} {personagem.classe})"
            )

        try:
            opcao = int(input("Escolha um personagem: "))

            if opcao not in range(1, len(self.personagens) + 1):
                print("Opção inválida.")
                return None

            return self.personagens[opcao - 1]

        except ValueError:
            print("Digite um número válido.")
            return None

    def visualizar_personagens(self):

        if not self.personagens:
            print("\nNenhum personagem foi criado.")
            return

        personagem = self.escolher_personagem()

        if personagem:
            personagem.mostrar_status()

    def lutar(self):

        if len(self.personagens) < 2:
            print("\nVocê precisa criar pelo menos dois personagens.")
            return

        jogador = self.escolher_personagem()

        if jogador is None:
            return

        adversarios = [
            personagem for personagem in self.personagens
            if personagem is not jogador
        ]

        computador = random.choice(adversarios)

        print("\nO computador escolheu seu personagem!")
        print(
            f"{computador.nome} "
            f"({computador.raca} {computador.classe})"
        )

        batalha = Batalha(jogador, computador)
        batalha.iniciar()

    def executar(self):

        while True:

            print("\n========== RPG ==========")
            print("1 - Criar personagem")
            print("2 - Visualizar personagens")
            print("3 - Lutar")
            print("4 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.criar_personagem()

            elif opcao == "2":
                self.visualizar_personagens()

            elif opcao == "3":
                self.lutar()

            elif opcao == "4":
                print("Encerrando o jogo...")
                break

            else:
                print("Opção inválida.")



jogo = JogoRPG()
jogo.executar()
