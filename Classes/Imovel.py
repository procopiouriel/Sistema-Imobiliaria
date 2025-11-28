


class Imovel:

    def __init__(self, id, tipo, endereco, cep, cidade, estado, disponivel, area, proprietario):
        self.id = id
        self.tipo = tipo
        self.endereco = endereco
        self.cep = cep
        self.cidade = cidade
        self.estado = estado
        self.disponivel = disponivel
        self.area = area
        self.proprietario = proprietario
        self.locatario = None

    def exibir(self):
        print("\nInformações do Imóvel")
        print(f"ID: {self.id}")
        print(f"Tipo: {self.tipo}")
        print(f"Endereço: {self.endereco}")
        print(f"CEP: {self.cep}")
        print(f"Cidade: {self.cidade}")
        print(f"Estado: {self.estado}")
        print(f"Área: {self.area} m²")
        print(f"Disponível: {'Sim' if self.disponivel else 'Não'}")
        print(f"Proprietário: {self.proprietario.nome if self.proprietario else 'Nenhum'}")

    def alugar(self, cliente=None, corretor=None):
        if not self.disponivel:
            if cliente and corretor:
                print(f"\nO imóvel {self.id} do proprietário {self.proprietario.nome} já está alugado.")
            else:
                print(f"\nO imóvel {self.id} já está alugado no momento.")
            return False

        self.disponivel = False
        if cliente:
            self.locatario = cliente
            print(f"\nO corretor {corretor.nome} alugou o imóvel {self.id} do proprietário {self.proprietario.nome} para o cliente {cliente.nome}.")
        else:
            print(f"\nO imóvel {self.id} foi alugado com sucesso!")
        return True
    
    def atualizar_imovel(self):
        print("\nAtualizar Imóvel")
        print("1 - Endereço")
        print("2 - CEP")
        print("3 - Cidade")
        print("4 - Estado")
        print("5 - Área")
        print("6 - Disponível (Sim/Não)")
        print("0 - Cancelar")

        opc = input("Escolha o que deseja atualizar: ")

        if opc == "1":
            self.endereco = input("Novo endereço: ")
        elif opc == "2":
            self.cep = input("Novo CEP: ")
        elif opc == "3":
            self.cidade = input("Nova cidade: ")
        elif opc == "4":
            self.estado = input("Novo estado: ")
        elif opc == "5":
            self.area = input("Nova área (m²): ")
        elif opc == "6":
            novo = input("Disponível? (s/n): ").lower()
            self.disponivel = (novo == "s")
        elif opc == "0":
            print("Cancelado")
            return
        else:
            print("Opção inválida!")
            return

        print("\nDado atualizado com sucesso!")

    def verificar_disponibilidade(self):
        if self.disponivel:
            print(f"\nO imóvel {self.id} está disponível para aluguel.")
        else:
            print(f"\nO imóvel {self.id} NÃO está disponível no momento.")

    def alterar_status(self):
        print("\nAlterar Status do Imóvel")
        print("1 - Tornar DISPONÍVEL")
        print("2 - Tornar INDISPONÍVEL")

        opc = input("Escolha a opção: ")

        if opc == "1":
            self.disponivel = True
            print(f"O imóvel {self.id} agora está DISPONÍVEL.")
        elif opc == "2":
            self.disponivel = False
            print(f"O imóvel {self.id} agora está INDISPONÍVEL.")
        else:
            print("Opção inválida. Nenhuma alteração feita.")

class Apartamento(Imovel):
    def __init__(self, id, valor_aluguel, area, numero_andar, valor_condominio, elevador, aceita_animais, bloco,
                 proprietario, endereco, cep, cidade, estado, disponivel=True):

        super().__init__(id, "Apartamento", endereco, cep, cidade, estado, disponivel, area, proprietario)

        self.valor_aluguel = valor_aluguel
        self.numero_andar = numero_andar
        self.valor_condominio = valor_condominio
        self.elevador = elevador
        self.aceita_animais = aceita_animais
        self.bloco = bloco

    def exibir(self):
        print("\n--- Apartamento ---")
        super().exibir()
        print(f"Valor Aluguel: R$ {self.valor_aluguel}")
        print(f"Andar: {self.numero_andar}")
        print(f"Condomínio: R$ {self.valor_condominio}")
        print(f"Elevador: {self.elevador}")
        print(f"Aceita Animais: {self.aceita_animais}")
        print(f"Bloco: {self.bloco}")

class Casa(Imovel):
    def __init__(self, id, valor_aluguel, tamanho, numero_comodos, numero_andar, tamanho_quintal,
                 tem_condominio, tem_energia_solar, proprietario, endereco, cep, cidade, estado,
                 disponivel=True):
        
        super().__init__(id, "Casa", endereco, cep, cidade, estado, disponivel, tamanho, proprietario)
        
        self.valor_aluguel = valor_aluguel
        self.numero_comodos = numero_comodos
        self.numero_andar = numero_andar
        self.tamanho_quintal = tamanho_quintal
        self.tem_condominio = tem_condominio
        self.tem_energia_solar = tem_energia_solar

    def exibir(self):
        print("\nCasa")
        super().exibir()
        print(f"Valor: R$ {self.valor_aluguel}")
        print(f"Cômodos: {self.numero_comodos}")
        print(f"Quintal: {self.tamanho_quintal} m²")
        print(f"Condomínio: {self.tem_condominio}")
        print(f"Energia Solar: {self.tem_energia_solar}")

    def calcular_valor_aluguel(self):
        valor_total = self.valor_aluguel
        if self.tem_condominio:
            valor_total += 200
        return valor_total

    def atualizar_casa(self):
        super().atualizar_imovel()
        print("\n=== Atualizar Dados da Casa ===")
        print("1 - Valor do Aluguel")
        print("2 - Número de Cômodos")
        print("3 - Número de Andar")
        print("4 - Tamanho do Quintal")
        print("5 - Condomínio (Sim/Não)")
        print("6 - Energia Solar (Sim/Não)")
        print("0 - Sair")

        opc = input("Escolha o que deseja atualizar: ")

        if opc == "1":
            self.valor_aluguel = float(input("Novo valor de aluguel: "))
        elif opc == "2":
            self.numero_comodos = int(input("Novo número de cômodos: "))
        elif opc == "3":
            self.numero_andar = int(input("Novo número de andar: "))
        elif opc == "4":
            self.tamanho_quintal = float(input("Novo tamanho do quintal: "))
        elif opc == "5":
            novo = input("Tem condomínio? (s/n): ").lower()
            self.tem_condominio = (novo == "s")
        elif opc == "6":
            novo = input("Tem energia solar? (s/n): ").lower()
            self.tem_energia_solar = (novo == "s")
        elif opc == "0":
            return
        else:
            print("Opção inválida!")
            return

        print("Dados da casa atualizados com sucesso!")

    def verificar_regras(self):
        print("\nInformações da Casa:")
        print(f"Número de Andar: {self.numero_andar}")
        print(f"Número de Cômodos: {self.numero_comodos}")
        print(f"Tamanho do Quintal: {self.tamanho_quintal} m²")
        print(f"Área Total: {self.area} m²")
        print(f"Condomínio: {self.tem_condominio}")
        print(f"Energia Solar: {self.tem_energia_solar}")

    def listar_comodos(self):
        print(f"\nA casa possui {self.numero_comodos} cômodos.")

