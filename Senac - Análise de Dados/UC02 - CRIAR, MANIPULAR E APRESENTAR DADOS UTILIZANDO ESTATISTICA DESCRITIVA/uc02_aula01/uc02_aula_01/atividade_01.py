# Atividade 1
# Você atua na biblioteca de uma escola e foi encarregado de organizar os dados dos livros por categoria. A coordenação pedagógica está desenvolvendo um relatório de uso da biblioteca e entregou dois levantamentos:
# 1. A quantidade total de livros disponíveis inicialmente por categoria.
# Literatura Brasileira (12), Literatura Estrangeira (9), Ciências (18), Matemática (14), História (20)
# 2. A quantidade de livros que já foram emprestados em cada uma dessas categorias.
# Literatura Brasileira (4), Literatura Estrangeira (2), Ciências (7), Matemática (5), História (6)
# Além disso, foi informado que a escola acaba de adicionar a categoria Filosofia, mas os livros ainda não chegaram.
# A direção pediu, que você calcule quantos livros ainda estão disponiveis para empréstimo em cada categoria, ignore a categoria, que ainda está sem livros e destaque quais categorias ainda possuem mais de 5 livros disponiveis.

import pandas as pd

# Dados Informados
livros = ['Literatura Brasileira', 'Literatura Estrangeira', 'Ciências', 'Matemática', 'História']
quantidade_livros = [12, 9, 18, 14, 20]
emprestimos = [4, 2, 7, 5, 6]

# Criando as Séries

acervo_total = pd.Series(quantidade_livros, index=livros) # Série com o acervo total
acervo_emprestado = pd.Series(emprestimos, index=livros) # Série com a quantidade emprestada

# Calculo dos livros disponíveis
acervo_disponivel = (acervo_total - acervo_emprestado) # Série com a quantidade disponível (Total - Emprestado)

# Adição da nova categoria Filosofia com valor ausente
acervo_total.loc['Filosofia'] = None
acervo_emprestado['Filosofia'] = None
acervo_disponivel['Filosofia'] = None

# Filtrando os com estoque acima de 5

acervo_maisdecinco = acervo_disponivel[acervo_disponivel > 5] # Compara o acervo disponível com ele mesmo, com a série do lado de fora do [] para não gerar resultado booleano

# Exibição dos dados filtrados

print('Categorias com mais de 5 livros disponíveis para empréstimo: ')
print(acervo_maisdecinco)
