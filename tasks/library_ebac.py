#* Caixa rápido da Livraria EBAC
# 1. Leia a quantidade de livros (número inteiro)
print("Digite a quantidade de livros: ")
quantidade_de_livros = input()

# 2. Leia o preço unitário (em reais, número inteiro)
print("Digite o preço unitário: ")
preco_unitario = input()

# 3. Calcule o total e mostre na tela no formato: Total: R$ 90

total = int(quantidade_de_livros) *  int(preco_unitario)
print(f"Total: R$ {total}")