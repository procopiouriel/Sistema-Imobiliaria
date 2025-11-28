from Classes.Imovel import Casa
from Classes.Imovel import Apartamento

class Pessoa:
    def __init__(self, id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.email = email
        self.data_nascimento = data_nascimento
        self.ativo = ativo
        self.data_cadastro = data_cadastro

   

    def atualizar(self):
        while True:
            print("\nAtualizar Cliente")
            print("1 - Nome")
            print("2 - CPF")
            print("3 - Telefone")
            print("4 - Email")
            print("5 - Data de Nascimento")
            print("6 - Ativo / Inativo")
            print("0 - Sair")
            
            opc = input("Escolha o que deseja atualizar: ")

            if opc == "1":
                self.nome = input("Novo nome: ")
                print("Nome atualizado!")
            elif opc == "2":
                self.cpf = input("Novo CPF: ")
                print("CPF atualizado!")
            elif opc == "3":
                self.telefone = input("Novo telefone: ")
                print("Telefone atualizado!")
            elif opc == "4":
                self.email = input("Novo email: ")
                print("Email atualizado!")
            elif opc == "5":
                self.data_nascimento = input("Nova data de nascimento (dd/mm/aaaa): ")
                print("Data de nascimento atualizada!")
            elif opc == "6":
                novo = input("Cliente está ativo? (s/n): ").lower()
                self.ativo = (novo == "s")
                print("Status atualizado!")
            elif opc == "0":
                print("Saindo do menu de atualização...")
                break
            else:
                print("Opção inválida!")

        print("\nDados atualizados:")
        self.exibir()

    def remover(self):
        self.ativo = False
        print("Cliente removido (inativado).")
        
    def exibir(self):
        print("\nDados do Cliente")
        print(f"ID: {self.id}")
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.cpf}")
        print(f"Telefone: {self.telefone}")
        print(f"Email: {self.email}")
        print(f"Data de Nascimento: {self.data_nascimento}")
        print(f"Ativo: {self.ativo}")
        print(f"Data de Cadastro: {self.data_cadastro}")

    def validar_cpf(self):
        cpf = ''.join(filter(str.isdigit, self.cpf))
        if len(cpf) != 11:
            return False
        if cpf == cpf[0] * 11:
            return False

        def calc_dig(cpf, peso):
            soma = sum(int(cpf[i]) * (peso - i) for i in range(peso - 1))
            resto = soma % 11
            return '0' if resto < 2 else str(11 - resto)

        dig1 = calc_dig(cpf, 10)
        dig2 = calc_dig(cpf, 11)

class Proprietario(Pessoa):

    def __init__(self, id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro,
                 agencia, conta, renda, total_imoveis, pix):
        
        super().__init__(id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro)

        self.agencia = agencia
        self.conta = conta
        self.renda = renda
        self.total_imoveis = total_imoveis
        self.pix = pix

        self.imoveis = []


    def cadastrar(self):
        print("Cadastro de Proprietario")
        self.id = input("ID: ")
        self.nome = input("Nome: ")
        self.cpf = input("CPF: ")
        self.telefone = input("Telefone: ")
        self.email = input("Email: ")
        self.data_nascimento = input("Data de Nascimento (dd/mm/aaaa): ")
        self.ativo = True
        self.data_cadastro = input("Data de Cadastro (dd/mm/aaaa): ")
        self.agencia = input("Agencia Bancaria: ")
        self.conta = input("Conta Bancaria: ")
        self.renda = input("Renda: ")
        self.total_imoveis = input("Total de imóveis: ")
        self.pix = input("Pix: ")

        print("\nCliente cadastrado com sucesso!")
        self.exibir()

    def exibir(self):
        print("\nDados do Proprietário")
        super().exibir() 
        print(f"Agência: {self.agencia}")
        print(f"Conta: {self.conta}")
        print(f"Renda: {self.renda}")
        print(f"Total de Imóveis: {self.total_imoveis}")
        print(f"Chave Pix: {self.pix}")

    def cadastrar_imovel(self):

        print("\nQual tipo de imóvel deseja cadastrar?")
        print("1 - Casa")
        print("2 - Apartamento")
        tipo = input("Escolha: ")

        id = input("ID do imóvel: ")
        area = input("Área (m²): ")
        endereco = input("Endereço: ")
        cep = input("CEP: ")
        cidade = input("Cidade: ")
        estado = input("Estado: ")

        if tipo == "1": 
            valor = input("Valor da casa: ")
            numero_comodos = input("Número de cômodos: ")
            tamanho_quintal = input("Tamanho do quintal (m²): ")
            quantidadeAndares = input("Quantidade andares: ")
            valor_condominio = input("Valor do condomínio: ")
            energia_solar = input("Possui energia solar? (s/n): ")

            imovel = Casa(id, valor, area, numero_comodos, quantidadeAndares, tamanho_quintal, valor_condominio, energia_solar, self, endereco, cep, cidade, estado)
            

        elif tipo == "2":  
            valor_aluguel = input("Valor do aluguel: ")
            numero_andar = input("Número do andar: ")
            valor_condominio = input("Valor do condomínio: ")
            elevador = input("Possui elevador? (s/n): ")
            aceita_animais = input("Aceita animais? (s/n): ")
            bloco = input("Bloco: ")

            imovel = Apartamento(id, valor_aluguel, area, numero_andar, valor_condominio, elevador, aceita_animais, bloco, self, endereco, cep, cidade, estado)

        else:
            print("Tipo inválido!")
            return None

        self.imoveis.append(imovel)

        print("\nImóvel cadastrado com sucesso!")
        return imovel

    def remover_imovel(self):
        if not self.imoveis:
            print("Este proprietário não possui imóveis cadastrados.")
            return

        print("\nImóveis do Proprietário")
        for imovel in self.imoveis:
            print(f"ID: {imovel.id} - Endereço: {imovel.endereco}")

        id_escolhido = input("\nDigite o ID do imóvel que deseja remover: ")

        for imovel in self.imoveis:
            if imovel.id == id_escolhido:
                self.imoveis.remove(imovel)
                print("Imóvel removido com sucesso!")
                return 

        print("Nenhum imóvel encontrado com esse ID.")

    def listar_imoveis(self):
        if not self.imoveis:
            print("Este proprietário não possui imóveis cadastrados.")
            return

        print("\nLista de Imóveis do Proprietário")

        for imovel in self.imoveis:
            tipo = imovel.__class__.__name__  
            print(f"ID: {imovel.id}")
            print(f"Tipo: {tipo}")
            print(f"Endereço: {imovel.endereco}")
            print(f"Cidade: {imovel.cidade} - Estado: {imovel.estado}")
            print(f"Área: {imovel.area} m²")
            print(f"Disponível: {'Sim' if imovel.disponivel else 'Não'}")

    def atualizar_conta(self):
        nova = input("Digite a nova conta: ")
        self.conta = nova
        print("Conta atualizada com sucesso!")

    def atualizar_agencia(self):
        nova = input("Digite a nova agência: ")
        self.agencia = nova
        print("Agência atualizada com sucesso!")
    
    def atualizar_pix(self):
        nova = input("Digite a nova chave Pix: ")
        self.pix = nova
        print("Chave Pix atualizada com sucesso!") 

class Corretor(Pessoa):

    def __init__(self, id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro,
                 total_alugueis, disponivel, salario, cep, endereco, cidade, estado, conta):
        
        super().__init__(id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro)

        self.total_alugueis = total_alugueis
        self.disponivel = disponivel
        self.salario = salario
        self.cep = cep
        self.endereco = endereco
        self.cidade = cidade
        self.estado = estado
        self.conta = conta
        self.locatario = None 


    def cadastrar(self):
        print("Cadastro de Corretor")
        self.id = input("ID: ")
        self.nome = input("Nome: ")
        self.cpf = input("CPF: ")
        self.telefone = input("Telefone: ")
        self.email = input("Email: ")
        self.data_nascimento = input("Data de Nascimento (dd/mm/aaaa): ")
        self.ativo = True
        self.data_cadastro = input("Data de Cadastro (dd/mm/aaaa): ")
        self.total_alugueis = input("Total alugueis: ")
        novo = input("Disponível? (s/n): ").lower()
        self.disponivel = (novo == "s")
        self.salario = input("Salario: ")
        self.cep = input("Cep: ")
        self.endereco = input("Endereço: ")
        self.cidade = input("Cidade: ")
        self.estado = input("Estado: ")
        self.conta = input("Conta: ")

        print("\nCliente cadastrado com sucesso!")
        self.exibir()
    def registrar_aluguel(self, imovel, cliente):
        if not self.disponivel:
            print(f"O corretor {self.nome} não está disponível no momento.")
            return False

        sucesso = imovel.alugar(cliente, self)  
        if sucesso:
            self.total_alugueis += 1
            print(f"Aluguel registrado com sucesso pelo corretor {self.nome}.")
        return sucesso

    def exibir_dados_corretor(self):
        print("\nDados do Corretor")
        super().exibir()
        print(f"Total de Aluguéis: {self.total_alugueis}")
        print(f"Disponível: {self.disponivel}")
        print(f"Salário: {self.salario}")
        print(f"Endereço: {self.endereco}")
        print(f"CEP: {self.cep}")
        print(f"Cidade: {self.cidade}")
        print(f"Estado: {self.estado}")
        print(f"Conta Bancária: {self.conta}")

    def atualizar_disponibilidade(self):
        novo = input(f"Corretor {self.nome} disponível? (s/n): ").lower()
        self.disponivel = (novo == "s")
        print(f"Disponibilidade atualizada: {'Sim' if self.disponivel else 'Não'}")

    def atualizar_salario(self):
        novo = input(f"Digite o novo salário do corretor {self.nome}: ")
        self.salario = float(novo)
        print(f"Salário atualizado: R$ {self.salario}")

    def atualizar_conta(self):
        nova = input(f"Digite a nova conta bancária do corretor {self.nome}: ")
        if nova:
            self.conta = nova
            print(f"Conta bancária atualizada para: {self.conta}")
        else:
            print("Nenhuma alteração feita.")

class Cliente(Pessoa):

    def __init__(self, id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro,
                 endereco, cep, cidade, estado, tipo_pagamento, status):
        
        super().__init__(id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro)

        self.endereco = endereco
        self.cep = cep
        self.cidade = cidade
        self.estado = estado
        
        self.tipo_pagamento = tipo_pagamento
        self.status = status


    def cadastrar(self):
        print("Cadastro de Cliente")
        self.id = input("ID: ")
        self.nome = input("Nome: ")
        self.cpf = input("CPF: ")
        self.telefone = input("Telefone: ")
        self.email = input("Email: ")
        self.data_nascimento = input("Data de Nascimento (dd/mm/aaaa): ")
        self.ativo = True
        self.data_cadastro = input("Data de Cadastro (dd/mm/aaaa): ")
        self.endereco = input("Endereço: ")
        self.cep = input("Cep: ")
        self.cidade = input("Cidade: ")
        self.estado = input("Estado: ")
        self.tipo_pagamento = input("Tipo Pagamento: ")
        self.status = input("Status: ")

        

        print("\nCliente cadastrado com sucesso!")
        self.exibir()

    def exibir_dados_cliente(self):
        print("\nDados do Cliente")
        super().exibir()
        print(f"Endereço: {self.endereco}")
        print(f"CEP: {self.cep}")
        print(f"Cidade: {self.cidade}")
        print(f"Estado: {self.estado}")
        print(f"Pagamento: {self.tipo_pagamento}")
        print(f"Status: {self.status}")
    
    def adicionar_aluguel(self, imovel):
        self.historico_aluguel.append(imovel)
        print(f"Imóvel {imovel.id} adicionado ao histórico de {self.nome}.")

    def avaliar_imovel(self, imovel, nota):
        print(f"O cliente {self.nome} avaliou o imóvel {imovel.id} com nota {nota}.")

    def exibir_dados(self):
        self.exibir_dados_cliente()
        print("Histórico de imóveis alugados:")
        for imovel in self.historico_aluguel:
            print(f"- ID: {imovel.id}, Tipo: {imovel.tipo}")

    def alterar_endereco(self, novo_endereco, novo_cep, nova_cidade, novo_estado):
        self.endereco = novo_endereco
        self.cep = novo_cep
        self.cidade = nova_cidade
        self.estado = novo_estado
        print(f"Endereço do cliente {self.nome} atualizado com sucesso.")

    def verificar_imovel(self, imovel):
        if imovel.disponivel:
            print(f"O imóvel {imovel.id} está disponível.")
        else:
            print(f"O imóvel {imovel.id} não está disponível no momento.")
