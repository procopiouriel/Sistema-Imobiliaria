from Classes.Pessoa import Cliente
from Classes.Pessoa import Corretor
from Classes.Pessoa import Proprietario

from Classes.Imovel import Casa
from Classes.Imovel import Apartamento


class App2:
    def __init__(self):
        self.clientes = []
        self.proprietarios = []
        self.corretores = []
        self.imoveis = []

   
    def menu(self):
        while True:
            print("\n=== Sistema de Gestão Imobiliária ===")
            print("1 - Clientes")
            print("2 - Proprietários")
            print("3 - Corretores")
            print("4 - Imóveis")
            print("5 - Casas")
            print("6 - Apartamentos")
            print("0 - Sair")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                self.menuClientes()
            elif opc == "2":
                self.menuProprietarios()
            elif opc == "3":
                self.menuCorretores()
            elif opc == "4":
                self.menuImoveis()
            elif opc == "5":
                self.menuCasas()
            elif opc == "6":
                self.menuApartamentos()
            elif opc == "0":
                print("Saindo do sistema...")
                break
            else:
                print("Opção inválida!")

    
    def menuClientes(self):
        while True:
            print("\n--- Menu Clientes ---")
            print("1 - Cadastrar Cliente")
            print("2 - Exibir Cliente")
            print("3 - Atualizar Cliente")
            print("4 - Alterar Endereço")
            print("5 - Adicionar Aluguel")
            print("6 - Avaliar Imóvel")
            print("7 - Verificar Imóvel")
            print("8 - Listar Histórico de Aluguéis")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")

            if opc == "1":
                c = Cliente("", "", "", "", "", "", True, "", "", "", "", "", "", "")
                c.cadastrar()
                self.clientes.append(c)
            elif opc == "2":
                self.selecionarCliente("exibir")
            elif opc == "3":
                self.selecionarCliente("atualizar")
            elif opc == "4":
                self.selecionarCliente("alterar_endereco")
            elif opc == "5":
                self.selecionarCliente("adicionar_aluguel")
            elif opc == "6":
                self.selecionarCliente("avaliar_imovel")
            elif opc == "7":
                self.selecionarCliente("verificar_imovel")
            elif opc == "8":
                self.selecionarCliente("exibir_dados")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def selecionarCliente(self, acao):
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
            return
        print("\nClientes cadastrados:")
        for i, c in enumerate(self.clientes):
            print(f"{i+1} - {c.nome}")
        idx = int(input("Escolha o cliente: ")) - 1
        if 0 <= idx < len(self.clientes):
            cliente = self.clientes[idx]
            if acao == "exibir":
                cliente.exibir_dados_cliente()
            elif acao == "atualizar":
                cliente.atualizar()
            elif acao == "alterar_endereco":
                novo_endereco = input("Novo endereço: ")
                novo_cep = input("Novo CEP: ")
                nova_cidade = input("Nova cidade: ")
                novo_estado = input("Novo estado: ")
                cliente.alterar_endereco(novo_endereco, novo_cep, nova_cidade, novo_estado)
            elif acao == "adicionar_aluguel":
                self.selecionar_imovel_para_cliente(cliente, "adicionar_aluguel")
            elif acao == "avaliar_imovel":
                self.selecionar_imovel_para_cliente(cliente, "avaliar_imovel")
            elif acao == "verificar_imovel":
                self.selecionar_imovel_para_cliente(cliente, "verificar")
            elif acao == "exibir_dados":
                cliente.exibir_dados()
        else:
            print("Cliente inválido.")

    def selecionar_imovel_para_cliente(self, cliente, acao):
        if not self.imoveis:
            print("Nenhum imóvel cadastrado.")
            return
        print("\nImóveis cadastrados:")
        for i, im in enumerate(self.imoveis):
            print(f"{i+1} - {im.id} ({im.tipo})")
        idx = int(input("Escolha o imóvel: ")) - 1
        if 0 <= idx < len(self.imoveis):
            imovel = self.imoveis[idx]
            if acao == "adicionar_aluguel":
                cliente.adicionar_aluguel(imovel)
            elif acao == "avaliar_imovel":
                nota = input("Digite a nota: ")
                cliente.avaliar_imovel(imovel, nota)
            elif acao == "verificar":
                cliente.verificar_imovel(imovel)
        else:
            print("Imóvel inválido.")

    
    def menuProprietarios(self):
        while True:
            print("\n--- Menu Proprietários ---")
            print("1 - Cadastrar Proprietário")
            print("2 - Exibir Proprietário")
            print("3 - Atualizar Conta")
            print("4 - Atualizar Agência")
            print("5 - Atualizar Pix")
            print("6 - Cadastrar Imóvel")
            print("7 - Remover Imóvel")
            print("8 - Listar Imóveis")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")
            if opc == "1":
                p = Proprietario("", "", "", "", "", "", True, "", "", "", "", 0, "")
                p.cadastrar()
                self.proprietarios.append(p)
            elif opc == "2":
                self.selecionarProprietario("exibir")
            elif opc == "3":
                self.selecionarProprietario("atualizar_conta")
            elif opc == "4":
                self.selecionarProprietario("atualizar_agencia")
            elif opc == "5":
                self.selecionarProprietario("atualizar_pix")
            elif opc == "6":
                self.selecionarProprietario("cadastrar_imovel")
            elif opc == "7":
                self.selecionarProprietario("remover_imovel")
            elif opc == "8":
                self.selecionarProprietario("listar_imoveis")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def selecionarProprietario(self, acao):
        if not self.proprietarios:
            print("Nenhum proprietário cadastrado.")
            return
        for i, p in enumerate(self.proprietarios):
            print(f"{i+1} - {p.nome}")
        idx = int(input("Escolha o proprietário: ")) - 1
        if 0 <= idx < len(self.proprietarios):
            p = self.proprietarios[idx]
            if acao == "exibir":
                p.exibir()
            elif acao == "atualizar_conta":
                p.atualizar_conta()
            elif acao == "atualizar_agencia":
                p.atualizar_agencia()
            elif acao == "atualizar_pix":
                p.atualizar_pix()
            elif acao == "cadastrar_imovel":
                imovel = p.cadastrar_imovel()
                if imovel:
                    self.imoveis.append(imovel)
            elif acao == "remover_imovel":
                p.remover_imovel()
            elif acao == "listar_imoveis":
                p.listar_imoveis()
        else:
            print("Proprietário inválido.")

   
    def menuCorretores(self):
        while True:
            print("\n--- Menu Corretores ---")
            print("1 - Cadastrar Corretor")
            print("2 - Exibir Corretor")
            print("3 - Atualizar Disponibilidade")
            print("4 - Atualizar Salário")
            print("5 - Atualizar Conta")
            print("6 - Registrar Aluguel")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")
            if opc == "1":
                c = Corretor("", "", "", "", "", "", True, "", 0, True, 0.0, "", "", "", "", "")
                c.cadastrar()
                self.corretores.append(c)
            elif opc == "2":
                self.selecionarCorretor("exibir")
            elif opc == "3":
                self.selecionarCorretor("atualizar_disponibilidade")
            elif opc == "4":
                self.selecionarCorretor("atualizar_salario")
            elif opc == "5":
                self.selecionarCorretor("atualizar_conta")
            elif opc == "6":
                self.selecionarCorretor("registrar_aluguel")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def selecionarCorretor(self, acao):
        if not self.corretores:
            print("Nenhum corretor cadastrado.")
            return
        for i, c in enumerate(self.corretores):
            print(f"{i+1} - {c.nome}")
        idx = int(input("Escolha o corretor: ")) - 1
        if 0 <= idx < len(self.corretores):
            c = self.corretores[idx]
            if acao == "exibir":
                c.exibir_dados_corretor()
            elif acao == "atualizar_disponibilidade":
                c.atualizar_disponibilidade()
            elif acao == "atualizar_salario":
                c.atualizar_salario()
            elif acao == "atualizar_conta":
                c.atualizar_conta()
            elif acao == "registrar_aluguel":
                self.selecionar_cliente_para_aluguel(c)
        else:
            print("Corretor inválido.")

    def selecionar_cliente_para_aluguel(self, corretor):
        if not self.clientes:
            print("Nenhum cliente cadastrado.")
            return
        for i, c in enumerate(self.clientes):
            print(f"{i+1} - {c.nome}")
        idx = int(input("Escolha o cliente: ")) - 1
        if 0 <= idx < len(self.clientes):
            cliente = self.clientes[idx]
            self.selecionar_imovel_para_cliente(cliente, "adicionar_aluguel")
        else:
            print("Cliente inválido.")

   
    def menuImoveis(self):
        while True:
            print("\n--- Menu Imóveis ---")
            print("1 - Exibir Imóvel")
            print("2 - Atualizar Imóvel")
            print("3 - Verificar Disponibilidade")
            print("4 - Alterar Status")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")
            if opc == "1":
                self.selecionarImovel("exibir")
            elif opc == "2":
                self.selecionarImovel("atualizar")
            elif opc == "3":
                self.selecionarImovel("verificar_disponibilidade")
            elif opc == "4":
                self.selecionarImovel("alterar_status")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def selecionarImovel(self, acao):
        if not self.imoveis:
            print("Nenhum imóvel cadastrado.")
            return
        for i, im in enumerate(self.imoveis):
            print(f"{i+1} - {im.id} ({im.tipo})")
        idx = int(input("Escolha o imóvel: ")) - 1
        if 0 <= idx < len(self.imoveis):
            im = self.imoveis[idx]
            if acao == "exibir":
                im.exibir()
            elif acao == "atualizar":
                im.atualizar_imovel()
            elif acao == "verificar_disponibilidade":
                im.verificar_disponibilidade()
            elif acao == "alterar_status":
                im.alterar_status()
        else:
            print("Imóvel inválido.")

    
    def menuCasas(self):
        while True:
            print("\n--- Menu Casas ---")
            print("1 - Exibir Casa")
            print("2 - Atualizar Casa")
            print("3 - Calcular Valor do Aluguel")
            print("4 - Verificar Regras")
            print("5 - Listar Cômodos")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")
            casas = [im for im in self.imoveis if isinstance(im, Casa)]
            if not casas:
                print("Nenhuma casa cadastrada.")
                return

            if opc == "1":
                self.selecionar_imovel_tipo(Casa, "exibir")
            elif opc == "2":
                self.selecionar_imovel_tipo(Casa, "atualizar_casa")
            elif opc == "3":
                self.selecionar_imovel_tipo(Casa, "calcular_valor_aluguel")
            elif opc == "4":
                self.selecionar_imovel_tipo(Casa, "verificar_regras")
            elif opc == "5":
                self.selecionar_imovel_tipo(Casa, "listar_comodos")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

   
    def menuApartamentos(self):
        while True:
            print("\n--- Menu Apartamentos ---")
            print("1 - Exibir Apartamento")
            print("2 - Atualizar Apartamento")
            print("3 - Calcular Valor do Aluguel")
            print("0 - Voltar")

            opc = input("Escolha uma opção: ")
            aps = [im for im in self.imoveis if isinstance(im, Apartamento)]
            if not aps:
                print("Nenhum apartamento cadastrado.")
                return

            if opc == "1":
                self.selecionar_imovel_tipo(Apartamento, "exibir")
            elif opc == "2":
                self.selecionar_imovel_tipo(Apartamento, "atualizar_apartamento")
            elif opc == "3":
                self.selecionar_imovel_tipo(Apartamento, "calcular_valor_aluguel")
            elif opc == "0":
                break
            else:
                print("Opção inválida!")

    def selecionar_imovel_tipo(self, tipo_class, acao):
        opcao = 0
        obj = ""
        for imovel in self.imoveis:
                print(str(opcao) + " - " + str(imovel.id))
                opcao = opcao + 1

        escolha = int(input("Escolha o imóvel: "))
        
    
        for i in range(opcao):
            if (self.imoveis[i].id == escolha):
                obj = self.imoveis[i]

        # verificar se a escolha existe
        if (escolha >= 1 and escolha >= opcao):
            # ações
            if acao == "exibir":
                obj.exibir()

            elif acao == "atualizar_casa":
                obj.atualizar_casa()

            elif acao == "atualizar_apartamento":
                obj.atualizar_apartamento()

            elif acao == "calcular_valor_aluguel":
                valor = obj.calcular_valor_aluguel()
                print("Valor do aluguel: R$", valor)

            elif acao == "verificar_regras":
                obj.verificar_regras()

            elif acao == "listar_comodos":
                obj.listar_comodos()

            else:
                print("Ação inválida.")

        


if __name__ == "__main__":
    app = App2()
    App2().menu()
