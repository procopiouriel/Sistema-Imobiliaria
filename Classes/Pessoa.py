


class Pessoa:
    def __init__(self, id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, tipoPessoa):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.telefone = telefone
        self.email = email
        self.dataNascimento = dataNascimento
        self.ativo = ativo
        self.dataCadastro = dataCadastro   
        self.tipoPessoa = tipoPessoa

    def cadastrar(self, tipoPessoa, id):
        if (tipoPessoa == "1"): #CLIENTE
            print("Cadastro de Cliente\n")

            nome = input("Nome: ")
            cpf = input("CPF: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            dataNascimento = input("Data de Nascimento (dd/mm/aaaa): ")
            ativo = True
            dataCadastro = input("Data de Cadastro (dd/mm/aaaa): ")
            endereco = input("Endereço: ")
            cep = input("Cep: ")
            cidade = input("Cidade: ")
            estado = input("Estado: ")
            tipoPagamento = input("Tipo Pagamento: ")
            status = input("Status: ")

            novoCliente = Cliente(id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, endereco, cep, cidade, estado, tipoPagamento, status, "1")

            print("\nCliente cadastrado com sucesso!")
            return novoCliente
        
        elif (tipoPessoa == "2"): #PROPRIETARIO
            print("Cadastro de Proprietario\n")

            nome = input("Nome: ")
            cpf = input("CPF: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            dataNascimento = input("Data de Nascimento (dd/mm/aaaa): ")
            ativo = True
            dataCadastro = input("Data de Cadastro (dd/mm/aaaa): ")
            agencia = input("Agencia: ")
            conta = input("Conta: ")
            renda = input("Renda: ")
            pix = input("Pix: ")
           

            novoProprietario = Proprietario(id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, agencia, conta, renda, pix, "2")

            print("\nProprietario cadastrado com sucesso!")
            return novoProprietario
        
        elif (tipoPessoa == "3"): #CORRETOR
            print("Cadastro de Corretor\n")

            nome = input("Nome: ")
            cpf = input("CPF: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            dataNascimento = input("Data de Nascimento (dd/mm/aaaa): ")
            ativo = True
            dataCadastro = input("Data de Cadastro (dd/mm/aaaa): ")
            totalAlugueis = input("Total alugueis: ")
            disponivel = input("Disponivel: ")
            salario = input("Salario: ")
            cep = input("Cep: ")
            endereco = input("Endereço: ")
            cidade = input("Cidade: ")
            estado = input("Estado: ")
            conta = input("Conta: ")
           

            novoCorretor = Corretor(id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, totalAlugueis, disponivel, salario, cep, endereco, cidade, estado, conta, "3")

            print("\nCorretor cadastrado com sucesso!")
            return novoCorretor
        
    def exibir(self, tipoPessoa, listPessoas):
        if (tipoPessoa == "1"):  #EXIBIR CLIENTE
           
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "1"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do cliente: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "1"):
                        clienteSelecionado = cliente
                        print(f"\nId: {cliente.id}")
                        print(f"Nome: {cliente.nome}")
                        print(f"Cpf: {cliente.cpf}")
                        print(f"Telefone: {cliente.telefone}")
                        print(f"Email: {cliente.email}")
                        print(f"Data Nascimento: {cliente.dataNascimento}")
                        print(f"Ativo: {cliente.ativo}")
                        print(f"Data Cadastro: {cliente.dataCadastro}")
                        print(f"Endereço: {cliente.endereco}")
                        print(f"Cep: {cliente.cep}")
                        print(f"Cidade: {cliente.cidade}")
                        print(f"Estado: {cliente.estado}")
                        print(f"Forma Pagamento: {cliente.tipoPagamento}")
                        print(f"Status: {cliente.status}")
            else:
                print("Cliente não encontrado!")

            if (clienteSelecionado == ""):
                print("Cliente não encontrado!")

        if (tipoPessoa == "2"):  #EXIBIR proprietarios
           
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "2"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do proprietario: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "2"):
                        clienteSelecionado = cliente
                        print(f"\nId: {cliente.id}")
                        print(f"Nome: {cliente.nome}")
                        print(f"Cpf: {cliente.cpf}")
                        print(f"Telefone: {cliente.telefone}")
                        print(f"Email: {cliente.email}")
                        print(f"Data Nascimento: {cliente.dataNascimento}")
                        print(f"Ativo: {cliente.ativo}")
                        print(f"Data Cadastro: {cliente.dataCadastro}")
                        print(f"Agencia: {cliente.agencia}")
                        print(f"Conta: {cliente.conta}")
                        print(f"Renda: {cliente.renda}")
                        print(f"Pix: {cliente.pix}")
                        
            else:
                print("Proprietario não encontrado!")
            
            if (clienteSelecionado == ""):
                print("Proprietario não encontrado!")

        if (tipoPessoa == "3"):  #EXIBIR corretores
            
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "3"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                   
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do corretor: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "3"):
                        clienteSelecionado = cliente
                        print(f"\nId: {cliente.id}")
                        print(f"Nome: {cliente.nome}")
                        print(f"Cpf: {cliente.cpf}")
                        print(f"Telefone: {cliente.telefone}")
                        print(f"Email: {cliente.email}")
                        print(f"Data Nascimento: {cliente.dataNascimento}")
                        print(f"Ativo: {cliente.ativo}")
                        print(f"Total alugueis: {cliente.totalAlugueis}")
                        print(f"Disponivel: {cliente.disponivel}")
                        print(f"Salario: {cliente.salario}")
                        print(f"Cep: {cliente.cep}")
                        print(f"Endereço: {cliente.endereco}")
                        print(f"Cidade: {cliente.cidade}")
                        print(f"Estado: {cliente.estado}")
                        print(f"Conta: {cliente.conta}")
            else:
                print("Corretor não encontrado!")         
            
            if (clienteSelecionado == ""):
                print("Corretor não encontrado!")

    def atualizar(self, tipoPessoa, listPessoas):
        if (tipoPessoa == "1"):#ATUALIZAR CLIENTE
            
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "1"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do cliente: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "1"):
                        clienteSelecionado = cliente
                        
                        print(f"\nNome atual: {cliente.nome}")
                        cliente.nome = input("Novo nome: ")

                        print(f"\nCpf atual: {cliente.cpf}")
                        cliente.cpf = input("Novo cpf: ")

                        print(f"\nTelefone: {cliente.telefone}")
                        cliente.telefone = input("Novo telefone: ")

                        print(f"\nEmail atual: {cliente.email}")
                        cliente.email = input("Novo email: ")

                        print(f"\nData Nascimento atual: {cliente.dataNascimento}")
                        cliente.dataNascimento = input("Nova data de nascimento: ")

                        print(f"\nAtivo atual: {cliente.ativo}")
                        cliente.ativo = input("Novo ativo: ")

                        print(f"\nData Cadastro atual: {cliente.dataCadastro}")
                        cliente.dataCadastro = input("Novo data cadastro: ")

                        print(f"\nEndereço atual: {cliente.endereco}")
                        cliente.endereco = input("Novo endreço: ")

                        print(f"\nCep atual: {cliente.cep}")
                        cliente.cep = input("Novo cep: ")

                        print(f"\nCidade atual: {cliente.cidade}")
                        cliente.cidade = input("Novo cidade: ")

                        print(f"\nEstado atual: {cliente.estado}")
                        cliente.estado = input("Novo estado: ")

                        print(f"\nForma Pagamento atual: {cliente.tipoPagamento}")
                        cliente.tipoPagamento = input("Novo tipo pagamento: ")

                        print(f"\nStatus atual: {cliente.status}")
                        cliente.status = input("Novo status: ")

                        print("Cliente atualizado com sucesso!")
            else:
                print("Cliente não encontrado!")

            if (clienteSelecionado == ""):
                print("Cliente não encontrado!")

        if (tipoPessoa == "2"):#ATUALIZAR proprietario
            
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "2"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do proprietario: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "2"):
                        clienteSelecionado = cliente
                    
                        
                        print(f"\nNome atual: {cliente.nome}")
                        cliente.nome = input("Novo nome: ")

                        print(f"\nCpf atual: {cliente.cpf}")
                        cliente.cpf = input("Novo cpf: ")

                        print(f"\nTelefone: {cliente.telefone}")
                        cliente.telefone = input("Novo telefone: ")

                        print(f"\nEmail atual: {cliente.email}")
                        cliente.email = input("Novo email: ")

                        print(f"\nData Nascimento atual: {cliente.dataNascimento}")
                        cliente.dataNascimento = input("Nova data de nascimento: ")

                        print(f"\nAtivo atual: {cliente.ativo}")
                        cliente.ativo = input("Novo ativo: ")

                        print(f"\nData Cadastro atual: {cliente.dataCadastro}")
                        cliente.dataCadastro = input("Novo data cadastro: ")

                        print(f"\nAgencia atual: {cliente.agencia}")
                        cliente.endereco = input("Nova agencia: ")

                        print(f"\nConta atual: {cliente.conta}")
                        cliente.cep = input("Novo conta: ")

                        print(f"\nRenda atual: {cliente.renda}")
                        cliente.cidade = input("Novo renda: ")

                        print(f"\nPix atual: {cliente.pix}")
                        cliente.estado = input("Novo pix: ")

                        

                        print("Proprietario atualizado com sucesso!")
            else:
                print("Proprietario não encontrado!")

            if (clienteSelecionado == ""):
                print("Proprietario não encontrado!")

        if (tipoPessoa == "3"):#ATUALIZAR CORRETOR
           
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "3"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):

                idCliente = int(input("Selecione o nome do corretor: "))

                for cliente in listPessoas:
                    if (cliente.id == idCliente and cliente.tipoPessoa == "3"):
                        clienteSelecionado = cliente
                    
                        
                        print(f"\nNome atual: {cliente.nome}")
                        cliente.nome = input("Novo nome: ")

                        print(f"\nCpf atual: {cliente.cpf}")
                        cliente.cpf = input("Novo cpf: ")

                        print(f"\nTelefone: {cliente.telefone}")
                        cliente.telefone = input("Novo telefone: ")

                        print(f"\nEmail atual: {cliente.email}")
                        cliente.email = input("Novo email: ")

                        print(f"\nData Nascimento atual: {cliente.dataNascimento}")
                        cliente.dataNascimento = input("Nova data de nascimento: ")

                        print(f"\nAtivo atual: {cliente.ativo}")
                        cliente.ativo = input("Novo ativo: ")

                        print(f"\nData Cadastro atual: {cliente.dataCadastro}")
                        cliente.dataCadastro = input("Novo data cadastro: ")

                        print(f"Total alugueis atual: {cliente.totalAlugueis}")
                        cliente.totalAlugueis = input("Novo total de aluguel: ")

                        print(f"Disponivel atual: {cliente.disponivel}")
                        cliente.disponivel = input("Novo disponivel: ")

                        print(f"Salario atual: {cliente.salario}")
                        cliente.salario = input("Novo salario: ")

                        print(f"Cep atual: {cliente.cep}")
                        cliente.cep = input("Novo cep: ")

                        print(f"Endereço atual: {cliente.endereco}")
                        cliente.endereco = input("Novo endereco: ")

                        print(f"Cidade atual: {cliente.cidade}")
                        cliente.cidade = input("Nova cidade: ")

                        print(f"Estado atual: {cliente.estado}")
                        cliente.estado = input("Novo estado: ")

                        print(f"Conta atual: {cliente.conta}")
                        cliente.conta = input("Nova conta: ")
            else:
                print("Cliente não encontrado!")

            if (clienteSelecionado == ""):
                print("Cliente não encontrado!")
    
    def remover(self, tipoPessoa, listPessoas):
        if (tipoPessoa == "1"): #REMOVER CLIENTE
            
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "1"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do cliente para remoção: "))

                for i in range(len(listPessoas)):
                    if (listPessoas[i].id == idCliente):
                        clienteSelecionado = listPessoas[i]
                        del listPessoas[i] 
                        print("Cliente removido com sucesso!")
                        break     
            else:
                print("Cliente não encontrado!")

            if (clienteSelecionado == ""):
                 print("Cliente não encontrado!")

            if (tipoPessoa == "2"): #REMOVER PROPRIETARIO
               
                clienteSelecionado = ""
                clienteEncontrado = False

                for cliente in listPessoas:
                    if (cliente.tipoPessoa == "2"):
                        print(f"{str(cliente.id)} - {cliente.nome}")
                        
                        clienteEncontrado = True

                if (clienteEncontrado == True):
                    idCliente = int(input("Selecione o nome do proprietario para remoção: "))

                    for i in range(len(listPessoas)):
                        if (listPessoas[i].id == idCliente):
                            clienteSelecionado = listPessoas[i]
                            del listPessoas[i] 
                            print("Proprietario removido com sucesso!")
                            break

                else:
                    print("Cliente não encontrado!")

                if (clienteSelecionado == ""):
                    print("Cliente não encontrado!")

        if (tipoPessoa == "3"): #REMOVER CORRETOR
            
            clienteSelecionado = ""
            clienteEncontrado = False

            for cliente in listPessoas:
                if (cliente.tipoPessoa == "3"):
                    print(f"{str(cliente.id)} - {cliente.nome}")
                    
                    clienteEncontrado = True

            if (clienteEncontrado == True):
                idCliente = int(input("Selecione o nome do corretor para remoção: "))

                for i in range(len(listPessoas)):
                    if (listPessoas[i].id == idCliente):
                        clienteSelecionado = listPessoas[i]
                        del listPessoas[i] 
                        print("Corretor removido com sucesso!")
                        break

            else:
                print("Cliente não encontrado!")

            if (clienteSelecionado == ""):
                 print("Cliente não encontrado!")



class Cliente(Pessoa):
    def __init__(self, id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, endereco, cep, cidade, estado, tipoPagamento, status, tipoPessoa):  
        self.endereco = endereco
        self.cep = cep
        self.cidade = cidade
        self.estado = estado
        self.tipoPagamento = tipoPagamento
        self.status = status
        super().__init__(id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, tipoPessoa)
        self.nome = nome
        self.tipoPessoa = tipoPessoa
        self.cpf = cpf
        self.telefone = telefone
        self.email = email
        self.dataNascimento = dataNascimento
        self.dataCadastro = dataCadastro
        self.ativo = ativo

    def avaliarImovel(self, imovel, nota):
        print(f"O cliente {self.nome} avaliou o imóvel {imovel.id} com nota {nota}.")




class Proprietario(Pessoa):
    def __init__(self, id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro,
                 agencia, conta, renda, pix, tipoPessoa):
        
        super().__init__(id, nome, cpf, telefone, email, data_nascimento, ativo, data_cadastro, tipoPessoa)

        self.agencia = agencia
        self.conta = conta
        self.renda = renda
        self.pix = pix

        self.imoveis = []
        self.tipoPessoa = tipoPessoa

class Corretor(Pessoa):
    def __init__(self, id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro,
                 totalAlugueis, disponivel, salario, cep, endereco, cidade, estado, conta, tipoPessoa):
        
        super().__init__(id, nome, cpf, telefone, email, dataNascimento, ativo, dataCadastro, tipoPessoa)

        self.totalAlugueis = totalAlugueis
        self.disponivel = disponivel
        self.salario = salario
        self.cep = cep
        self.endereco = endereco
        self.cidade = cidade
        self.estado = estado
        self.conta = conta
        self.tipoPessoa = tipoPessoa









       

        

        

    





   