# 1. Crie uma lista de produtos
produtos = [
    ("Camiseta", 29.90, 50),
    ("Calça Jeans", 89.90, 25),
    ("Tênis", 129.90, 30),
    ("Meias", 9.90, 100),
    ("Boné", 39.90, 20),
    ("Jaqueta", 159.90, 15)  # Adicionei um 6º produto como exemplo extra
]

# 2. Imprima o inventário
print("Inventário da Loja:")
for indice, (nome, preco, quantidade) in enumerate(produtos):
    print(f"{indice}: Produto: {nome}, Preço: {preco:.2f}, Quantidade: {quantidade}")

# 3. Calcule o valor do inventário
valor_total_inventario = 0
for nome, preco, quantidade in produtos:
    valor_total_produto = preco * quantidade
    valor_total_inventario += valor_total_produto
    print(f"Produto: {nome} - Valor total: R$ {valor_total_produto:.2f}")

print(f"\nValor total do inventário: R$ {valor_total_inventario:.2f}")

# Versão alternativa mostrando cada cálculo
print("\n" + "="*50)
print("CÁLCULO DETALHADO DO INVENTÁRIO:")
print("="*50)

for i, (nome, preco, qtd) in enumerate(produtos):
    valor_produto = preco * qtd
    print(f"{i}. {nome:<15} | Preço unitário: R$ {preco:>7.2f} | "
          f"Quantidade: {qtd:>3} | Valor total: R$ {valor_produto:>8.2f}")

print("-"*50)
print(f"VALOR TOTAL DO INVENTÁRIO: R$ {valor_total_inventario:>8.2f}")