preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o percentual de desconto: "))

valor_desconto = preco * (desconto / 100)
novo_preco = preco - valor_desconto

print("Novo preço:", novo_preco)