# ##

# try:
#     n1 = input("Digite um numero: ")
#     n2 = input("Digite outro numero: ")
#     print(int(n1) / int(n2))
# except ValueError:
#     print("Isso não é um número válido")

# except ZeroDivisionError:
#     print("Zero não e divisivel")

# ##

# def pedir_inteiro(mensagem):
#     while True:
#         try:
#             return int(input(mensagem))
#         except ValueError:
#             print("Digite um número inteiro!")

# idade = pedir_inteiro("Sua idade: ")
# print(f"Idade registrada: {idade}")

# ##

# with open("ola.txt", "w", encoding="utf-8") as arquivo:
#     arquivo.write("Meu primeiro arquivo!\n")
#     arquivo.write("Criado com Python.\n")

# print("Arquivo gravado! Vá conferir na pasta.")

# ##

# frase = input("Digite seu dia")

# with open("diario.txt", "a", encoding="utf-8") as arquivo:
#     arquivo.write(frase + "\n")
    
# ##

# with open("ola.txt", "r", encoding="utf-8") as arquivo:
#     conteudo = arquivo.read()

# print(conteudo)

# ##

# with open("ola.txt", "r", encoding="utf-8") as arquivo:
#     for linha in arquivo:
#         print(linha.strip())
        
# ##

# try:
#     with open("ola.txt", "r", encoding="utf-8") as arquivo:
#         for linha in arquivo:
#             print(linha.strip())

# except FileNotFoundError:
#     print("Execute novamente, ou reecrie o arquivo")


##

# lista = []

# dados = input("Digite a sua lista")
# lista.append(dados)

# with open("lista.txt", "a", encoding="utf-8") as arquivo:
#     arquivo.write(str(lista))
    
## JEITO QUE EU FIZ

# lista = []

# try:
#     with open("notas.txt", "r", encoding="utf-8") as arquivo:
#         for linha in arquivo:
#             lista.append(float(linha.strip()))

# except FileNotFoundError:
#     print("Arquivo não encontrado")
    
# n1 = lista[0]
# n2 = lista[1]
# n3 = lista[2]
# n4 = lista[3]
# n5 = lista[4]

# media = (n1 + n2 + n3 + n4 + n5) / 5

# print(media)

## DO PROFESSOR

# notas = []

# with open("notas.txt", "r", encoding="utf-8") as arquivo:
#     for linha in arquivo:
#         notas.append(float(linha.strip()))

# print(f"Notas lidas: {notas}")
# print(f"Média: {sum(notas) / len(notas):.1f}")

##
# total = 0

# with open("produtos.txt", "r", encoding="utf-8") as arquivo:
#     for linha in arquivo:
#         nome, preco = linha.strip().split(";")
#         preco = float(preco)
#         total = total + preco
#         print(f"{nome} — R$ {preco:.2f}")

# print(f"TOTAL: R$ {total:.2f}")

##

# def carregar(lista):
#     with open(lista, "r", encoding="utf-8") as arquivo:
#         arquivo.read()
        
# def salvar(lista, dados, listar):
#     with open(lista, "a", encoding="utf-8") as arquivo:
#         arquivo.write(dados + "\n")
#         listar.append(dados)
# tarefas = []

# while True:
#     carregar(lista="lista2.txt")
#     dados = input("Digite: ")
#     salvar(lista="lista2.txt", dados=dados, listar=tarefas)
#     print(tarefas)

##

# PRECO = 25.00

# def pedir_inteiro(mensagem):
#     while True:
#         try:
#             return int(input(mensagem))
#         except ValueError:
#             print("Digite um número inteiro!")

# while True:
#     print()
#     print("1-Registrar  2-Relatório  3-Sair")
#     opcao = pedir_inteiro("Opção: ")

#     if opcao == 1:
#         cor = input("Cor: ")
#         qtd = pedir_inteiro("Quantidade: ")
#         total = qtd * PRECO
#         with open("vendas.txt", "a", encoding="utf-8") as arquivo:
#             arquivo.write(f"{cor};{qtd};{total}\n")
#         print(f"Venda registrada: R$ {total:.2f}")
#     elif opcao == 2:
#         try:
#             vendas = 0
#             faturamento = 0
#             with open("vendas.txt", "r", encoding="utf-8") as arquivo:
#                 for linha in arquivo:
#                     cor, qtd, total = linha.strip().split(";")
#                     vendas = vendas + 1
#                     faturamento = faturamento + float(total)
#             print(f"Vendas registradas: {vendas}")
#             print(f"Faturamento total: R$ {faturamento:.2f}")
#         except FileNotFoundError:
#             print("Nenhuma venda registrada ainda.")
#     elif opcao == 3:
#         break
#     else:
#         print("Opção inválida!")
        
##

# def salvar_tarefas(tarefas):
#     with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
#         for tarefa in tarefas:
#             arquivo.write(tarefa + "\n")

# def carregar_tarefas():
#     try:
#         tarefas = []
#         with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
#             for linha in arquivo:
#                 tarefas.append(linha.strip())
#         return tarefas
#     except FileNotFoundError:
#         return []

# tarefas = carregar_tarefas()

# while True:
#     print()
#     print("1-Adicionar  2-Listar  3-Remover  4-Sair")
#     opcao = int(input("Opção: "))

#     if opcao == 1:
#         tarefas.append(input("Nova tarefa: "))
#         salvar_tarefas(tarefas)
#     elif opcao == 2:
#         print(f"📋 Tarefas: {tarefas}")
#     elif opcao == 3:
#         tarefa = input("Qual remover? ")
#         if tarefa in tarefas:
#             tarefas.remove(tarefa)
#             salvar_tarefas(tarefas)
#         else:
#             print("Não encontrada!")
#     elif opcao == 4:
#         break
    
##


    