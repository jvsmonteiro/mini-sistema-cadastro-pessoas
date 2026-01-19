# Módulo auxiliar de teste de versões de um código que faz a mesma função.


# versão 1
def adicionarInfoArquivo(nome):
          
        while True:
            try:
                nomePessoa = str(input("Nome: ")).strip().title()
                idade = int(input("Idade: "))
            except (ValueError, TypeError):
                print("\033[31mERRO! Digite apenas caracteres válidos para nome e idade!\033[m")
            except KeyboardInterrupt:
                print("\033[31mERRO! O usuário preferiu não digitar!\033[m")
                break
            else:
                idade = str(idade)
                a = open(nome, "a+")
                a.write(f"{nomePessoa:<20} {idade:.3} anos\n")
                print("Pessoa cadastrada com sucesso!")
                a.close()
            
            while True:
                opcao = str(input("Você quer continuar? [s/n]")).strip().lower()
                if opcao in "sn":
                    break
                else:
                     print("\033[31mERRO! Digite apenas 's' ou 'n'!\033[m")
            if opcao == "n":
                print("Voltando ao menu principal...")
                break
                    



# versão 2
def adicionarInfoArquivo(nome):
    while True:
        while True:  
            nomePessoa = str(input("Nome: ")).strip().title()
            if not nomePessoa.replace(" ", "").isalpha():
                print("\033[31mERRO! Digite apenas letras para nome!\033[m")
                continue
            else:
                break

        try:
            idade = int(input("Idade: "))
        except ValueError:
            print("\033[31mERRO! Digite apenas números para idade!\033[m")
        else:
            idade = str(idade)
        
        a = open(nome, "a+")
        a.write(f"{nomePessoa:<20} {idade:.3} anos\n")
        print("Pessoa cadastrada com sucesso!")
        a.close()

        while True:
            opcao = str(input("Você quer cadastra uma nova pessoa? [s/n]")).strip().lower()
            if opcao in "sn":
                break
            else:
                print("\033[31mERRO! Digite apenas 's' ou 'n'!\033[m")
        if opcao == "n":
            print("Voltando ao menu principal...")
            break





# versão 3:
def adicionarInfoArquivo(nome):      
        while True:
            while True:
                    nomePessoa = str(input("Nome: ")).strip().title()
                    if not nomePessoa.replace(" ", "").isalpha():
                        print("\033[31mERRO! Digite apenas letras para nome!\033[m")
                    else: 
                        break
            while True:
                    idade = str(input("Idade: "))
                    if not idade.isdigit():
                        print("\033[31mERRO! Digite apenas números para idade!\033[m")
                    else:
                        break
                    
            try:
                a = open(nome, "a+")
                a.write(f"{nomePessoa:<20} {idade:.3} anos\n")
                print("Pessoa cadastrada com sucesso!")
                a.close()
            except:
                print("\033[31mERRO! Não foi possível realizar o cadastro da pessoa.\033[m")
                continue
                  
            while True:
                opcao = str(input("Você quer continuar? [s/n]")).strip().lower()
                if opcao in "sn":
                    break
                else:
                     print("\033[31mERRO! Digite apenas 's' ou 'n'!\033[m")
            if opcao == "n":
                print("Voltando ao menu principal...")
                break




# versão 4:
def adicionarInfoArquivo(nome):      
        while True:
            while True:
                    nomePessoa = str(input("Nome: ")).strip().title()
                    if not nomePessoa.replace(" ", "").isalpha():
                        print("\033[31mERRO! Digite apenas letras para nome!\033[m")
                    else: 
                        break
            while True:
                    idade = str(input("Idade: "))
                    if not idade.isdigit():
                        print("\033[31mERRO! Digite apenas números para idade!\033[m")
                    else:
                        break                    
            try:
                with open(nome, "a+") as arq:
                    arq.write(f"{nomePessoa:<20} {idade:.3} anos\n")
                    print("Pessoa cadastrada com sucesso!")
            except FileNotFoundError:
                print("\033[31mERRO! Arquivo não encontrado.\033[m")
                continue
            except PermissionError:
                print("\033[31mERRO! Sem permissão para escrever no arquivo.\033[m")
                continue
            except Exception as erro:
                print(f"\033[31mOccoreu um erro inesperado: {erro}.\033[m")
                continue
                  
            while True:
                opcao = str(input("Você quer continuar? [s/n]")).strip().lower()
                if opcao in "sn":
                    break
                else:
                     print("\033[31mERRO! Digite apenas 's' ou 'n'!\033[m")
            if opcao == "n":
                print("Voltando ao menu principal...")
                break