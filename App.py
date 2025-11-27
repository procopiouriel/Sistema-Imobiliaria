from Classes.Imovel import Imovel

def App():
    proprietarios = []
    quantidadeProprietarios = 0;

    
    print("Bem vindo ao [nomeSistema], excelência em gerenciamento!")
    print("Selecione opção desejada: ")

    print("=====-----=====-----=====-----=====")

    print("1- Cadastrar aluguel.")
    print("2- Editar aluguel.")
    print("3- Remover aluguel")
    print("4- Consultar alugueis")

    print("=====-----=====-----=====-----=====")

    print("5- Cadastrar pessoa")
    print("6- Editar pessoa")
    print("7- Remover pessoa")
    print("8- Consultar pessoa")

    print("=====-----=====-----=====-----=====")

    print("9- Cadastrar imóveu")
    print("10- Editar imóveu")
    print("11- Remover imóveu")
    print("12- Consultar imóveu")    

    opcao = int(input())

    if (opcao >= 1 and opcao <= 12):
        if (opcao == 1):
            if not proprietarios:
                print("ERROR: Para cadastrar imóveu, precisa de algum propriétario cadastrado!")
            else:
                novoImovel = Imovel()
                opcaoTipoImovel = int(input("O imóvel se trata de uma:\n1 - Casa\n2 - Apartamento\nEscolha: "))

                if (opcaoTipoImovel == 1):
                     
                     rua = input("Qual nome da rua/avenida da casa?: ")

                     cep = input("Qual o CEP da casa?:")
                     
                     cidade = input("Qual cidade se encontra a casa?: ")

                     estado = input("Qual estado se encontra a casa?: ")

                     valor = float(input("Qual o valor da casa?: "))

                     area = float(input("Quantos metros quadrados tem a casa (Area): "))

                     quantidadeComodos = int(input("Qual quantidade de comodos a casa possui?: "))

                     areaQuintal = float(input("Quantos metros quadrados tem o quintal?: "))

                     valorCondominio = float(input("Qual valor do condominio?\n(Se a casa não se encontra em condominio coloque 0): "))
                
                     energiaSolar = False;
                     print("A casa possui energia solar? \n1- Sim\n2-Não")
                     opcaoEnergiaSolar = int(input())
                     if (opcaoEnergiaSolar == 1):
                         opcaoEnergiaSolar = True;
                    
                     proprietario = "";
                     encontrouProprietario = False
                     nomeProprietario = input("Digite nome do proprietário da casa: ")
                     for i in range(quantidadeProprietarios):
                         if (proprietarios.nome == nomeProprietario):
                             encontrouProprietario = True;
                             break
                         else:
                             encontrouProprietario = False;
                     
                     if (encontrouProprietario == True):
                         proprietarios = nomeProprietario
                     else:
                         print("Proprietario digitado não encontra-se cadastrado no sistema!")
                         
                        

                    
                
                     novaCasa = Imovel.Casa(valor, area, quantidadeComodos, areaQuintal, valorCondominio, energiaSolar, proprietario, rua, cep, cidade, estado)

    else:
        print("Opção fora do intervalo de 1 a 12!")
    

App()










