produtos = {
    "arroz": 20,
    "feijao": 8,
    "macarrao": 5
}

busca = input("Digite o produto que deseja buscar: ")

if busca in produtos:
    print("Preço:", produtos[busca])
else:
    print("Não encontrado")