# Houve uma prova na sua aula e você passou. Parabéns!
# Mas você é uma pessoa ambiciosa. Você quer saber se é melhor do que o aluno médio da sua 
# turma.
# Você receberá uma lista com as notas dos seus colegas. Agora, calcule a média e compare
# com a sua nota!

# Volte truese você estiver melhor, caso contrário false!

# Observação:
# Seus pontos não estão incluídos na soma dos pontos da sua turma. Não se esqueça deles ao
# calcular a média!

def better_than_average(class_points, your_points):
    return your_points > sum(class_points) / len(class_points)
