'''
A dona quer pôr na vitrine o segundo livro mais caro de cada prateleira.

Complete a função segundo_mais_caro(precos): precos tem pelo menos 2 preços, todos diferentes; devolva (com return) o segundo maior. A função não pode alterar a lista precos que recebe.

Exemplos:

segundo_mais_caro([29.9, 45.0, 159.9, 36.9]) → 45.0
segundo_mais_caro([27.5, 79.9, 39.9, 32.0, 42.0]) → 42.0
segundo_mais_caro([10.0, 20.0]) → 10.0
'''
#! Solução com lista não alterada.
def segundo_mais_caro(precos):
    precos_ordenados = sorted(precos)
    return precos_ordenados[-2]

#* Teste a sua função com outros valores:
print(segundo_mais_caro([29.9, 45.0, 159.9, 36.9]))
print(segundo_mais_caro([27.5, 79.9, 39.9, 32.0, 42.0]))
print(segundo_mais_caro([10.0, 20.0]))