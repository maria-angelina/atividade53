# Cadastre pares nome e nota (0–10) repetidamente até o usuário digitar fim no nome.
# Ao final:
# mostre a quantidade de alunos;
# a média da turma;
# o melhor e o pior aluno (nome e nota).
# Desconsidere cadastros vazios e valide notas fora do intervalo.

alunos = []
while True:
    nome = input("nome(ou fim):")
    if nome.lower()== "fim":break
    try:
        nota =float(input("nota (o-10): "))

        if 0 <= nota <= 10:
            alunos.append((nome,nota))
        excep:pass
if alunos:
    media = sum(n for _,n in alunos) / len(alunos)
    melhor = max(alunos, key = lambda x: x[1])
    pior = min(alunos key=lambda x: x[1])
    print(f"/nalunos: {len(alunos)}") / (media:{media:.2})
print(f"melhor:{melhor[0]} ({melhor[1]})(pior: {pior[0]})({pior[1]})")

else:
print("nenhum aluno catratado")
