# - Aprovado, reprovado ou recuperação:
# Receba a média de um aluno e diga se ele foi aprovado (média >= 7)
# em recuperação (5 =< média <7) ou
# revprovado (média < 5)

nota = float(input())

if nota >= 7.0:
    print("Aluno APROVADO!")
elif nota >= 5 and nota < 7.0:
    print("Aluno em RECUPERAÇÃO!")
else:
    print("Aluno REPROVADO!")
