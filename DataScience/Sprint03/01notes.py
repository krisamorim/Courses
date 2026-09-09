#troubleshooting
# 1. Identify the delimeter (Although the file is a CSV, the delimiter is not always a comma, so identify the delimiter.)
# use the .head() method to check the first few rows of the file and identify the delimiter. For example, if the file is tab-delimited, you will see that the values are separated by tabs instead of commas.
# Use the sep= parameter so that the file import uses a different separator.

# → no parameter:
#   Afghanistan|Kajaki Hydroelectric Power Plant Afghanistan|33   0|32   322|65   119|Hydro|
# 0                                 Afghanistan|Kandahar DOG|10   0|31    67|65   795|Solar|
# 1                                 Afghanistan|Kandahar JOL|10   0|31   623|65   792|Solar|
# 2           Afghanistan|Mahipar Hydroelectric Power Plant ...   0|34   556|69  4787|Hydro|
# 3           Afghanistan|Naghlu Dam Hydroelectric Power Pla...   0|34   641|69   717|Hydro|
# 4           Afghanistan|Nangarhar (Darunta) Hydroelectric ...  55|34  4847|70  3633|Hydro|

# → using sep parameter: data = pd.read_csv('/datasets/gpp_modified.csv', sep='|')
#   Afghanistan       Kajaki Hydroelectric Power Plant Afghanistan   33,0   32,322   65,119  Hydro  Unnamed: 6
# 0  Afghanistan                                       Kandahar DOG   10,0    31,67   65,795  Solar         NaN
# 1  Afghanistan                                       Kandahar JOL   10,0   31,623   65,792  Solar         NaN
# 2  Afghanistan      Mahipar Hydroelectric Power Plant Afghanistan   66,0   34,556  69,4787  Hydro         NaN
# 3  Afghanistan   Naghlu Dam Hydroelectric Power Plant Afghanistan  100,0   34,641   69,717  Hydro         NaN
# 4  Afghanistan  Nangarhar (Darunta) Hydroelectric Power Plant ...  11,55  34,4847  70,3633  Hydro         NaN

# 2. handling the header

# → using header and name parameter
# header= None: this tells pandas that the file does not have a header row, so it will not treat the first row as column names.
# e.g.: data = pd.read_csv('/datasets/gpp_modified.csv', sep='|', header=None)

# → using name parameter: this allows you to specify the column names manually. You can provide a list of column names that correspond to the columns in the file.
# e.g.: 
# column_names = [
#     'country',
#     'name',
#     'capacity_mw',
#     'latitude',
#     'longitude',
#     'primary_fuel',
#     'owner'
# ]
# data = pd.read_csv('/datasets/gpp_modified.csv', sep='|', header=None, names=column_names)

# 3. handling supended points
# on read_csv() period is standard, lets use the dacimal parameter to specify that the decimal separator is a comma instead of a period.
# e.g.: data = pd.read_csv('/datasets/gpp_modified.csv', sep='|', header=None, names=column_names, decimal=',')

# 4. handling excel files
# reading first sheet: df = pd.read_excel('/datasets/product_reviews.xlsx')
# reading other sheet: df = pd.read_excel('/datasets/product_reviews.xlsx', sheet_name='reviewers') #using parameter sheet_name to specify the sheet to read. You can provide the name of the sheet or its index (starting from 0).
# P. S. we can also use index to specify the sheet: df = pd.read_excel('/datasets/product_reviews.xlsx', sheet_name=0) #this will read the first sheet, which is the default behavior of read_excel().

# -------------------------------------------------------------------------------------------
# TAREFA1
# import pandas as pd
# df_reviews = pd.reade_excel('/datasets/product_reviews.xlsx')

# #calcular o valor médio da coluna review em df_reviews
# average_review = df_reviews['review'].mean()
# -------------------------------------------------------------------------------------------

# # TAREFA2
# import pandas as pd

# df_products = pd.read_excel('/datasets/product_reviews.xlsx', sheet_name='products')

# #classifique o DataFrame pela coluna 'id' em ORDEM DECRESCENTE usando o método apropriado e armazene-o na variável sorted_df_products
# sorted_df_products = df_products.sort_values(by='id', ascending=False)

# 5. Método info()
# Número de linhas (RangeIndex: 34936 entries)
# Número de colunas (total 7 columns)
# Nome de cada coluna (Column)
# Número de valores em cada coluna que não estão ausentes (Non-Null Count)
# Tipo de dados de cada coluna (Dtype)

# 6. handling shape()
# retur a tuple
# use o data.shape() para obter dados sobre s tabela e armazenar em variáveis
# Ex: n_rows, n_cols = data.shape
#

# 7. sample()
# Ao contrário de head() e tail(), sample() seleciona 1 linha por padrão, E o resultado mudará cada vez que você executar o código. Isso porque sample() seleciona as linhas "aleatoriamente", mas você pode especificar o número de linhas que deseja selecionar usando o parâmetro n. Por exemplo, data.sample(n=5) selecionará 5 linhas aleatórias do DataFrame.

# Se você quiser usar sample() e sempre obter o mesmo resultado ao executar o código, precisará usar o parâmetro random_state= e configurá-lo para algum valor inteiro de sua escolha (qualquer número inteiro entre 0 e 4294967295). Aqui está um exemplo:
#e.g: print(data.sample(5, random_state=1369))

#--------------------------------------------------------------------------------------------
#Tarefa 1
'''
O pré-código já inclui código para imprimir as primeiras 5 linhas do conjunto de dados de usinas usando o método head(). Escreva um código que:

tenha uma amostra de 5 linhas aleatórias do conjunto de dados e as armazene na variável sample. Use random_state=543210 para a amostragem.
imprima a variável sample.

import pandas as pd

column_names = [
    'country',
    'name',
    'capacity_mw',
    'latitude',
    'longitude',
    'primary_fuel',
    'owner'
]
data = pd.read_csv(
    '/datasets/gpp_modified.csv',
    sep='|',
    header=None,
    names=column_names,
    decimal=',',
)

print(data.head())
print()

sample = data.sample(5, random_state=543210)
print(sample)

'''
#--------------------------------------------------------------------------------------------

# 8. Handling describe()
# O método describe() é usado para obter uma visão geral estatística de um DataFrame. Ele retorna várias estatísticas descritivas para cada coluna numérica do DataFrame, como contagem, média, desvio padrão, valor mínimo, percentis e valor máximo. Essas estatísticas podem ser úteis para entender a distribuição dos dados e identificar possíveis outliers ou tendências.

'''
TAREFA 1

import pandas as pd

column_names = [
    'country',
    'name',
    'capacity_mw',
    'latitude',
    'longitude',
    'primary_fuel',
    'owner'
]
data = pd.read_csv(
    '/datasets/gpp_modified.csv',
    sep='|',
    header=None,
    names=column_names,
    decimal=',',
)

1- basedo no código acima Obtenha uma visão geral apenas da coluna 'primary_fuel' chamando describe() nela e imprimindo o resultado.
Resposta: print(data['primary_fuel'].describe())

2- No resultado da tarefa anterior, descobrimos que existem 15 valores únicos na coluna 'primary_fuel'. Vamos verificar isso agora. Para fazer isso, chame o método nunique() nessa coluna. Atribua o resultado a uma variável chamada unique e imprima-a na tela.
Resposta: 
unique = data['primary_fuel'].nunique()
print(unique)

3.Agora verifique se o valor mais comum na coluna 'primary_fuel' realmente é 'Solar'. Para fazer isso:

3.1Filtre o DataFrame original, extraindo apenas as linhas em que 'primary_fuel' é igual a 'Solar' e armazene-o na variável solar_data.
solar_data = data[data['primary_fuel'] == 'Solar']
3.2Verifique a forma do DataFrame obtido e o armazene na variável solar_shape.
solar_shape = solar_data.shape
3.3Imprima a variável.

'''


#Tratamento de valores ausentes e duplicados
# 1. Verificando valores ausentes
# df.isna().sum() ou df.isnull().sum()

#outra forma é utilizando value_counts() para verificar a contagem de cada valor único em uma coluna. Se houver valores ausentes, eles aparecerão como NaN ou None na contagem.
# Ex: df_logs['source'].value_counts(dropna=False)
# Ex2: df_logs['source'].value_counts(dropna=False).sort_index()) #caso queira em ordem alfabética da coluna do nome do valores

# -------------------------------------------------------------------------------------------------
# TAREFA 1
'''
Tarefa 2
Agora vamos tentar ordenar os resultados por índice, e não por valor, para ver se isso acrescenta algum significado aos valores da coluna 'email'. Reescreva a variável email_values usando a ordenação e imprima o resultado.
'''

# -------------------------------------------------------------------------------------------------
#TAREFA 2
'''
Determinamos anteriormente que a coluna 'email' tem 13.953 valores não ausentes. Isso significa que mais de 90% dos dados estão ausentes! Filtre o DataFrame df_logs para que ele contenha apenas linhas onde não existam valores ausentes na coluna 'email'. Atribua os resultados filtrados a uma variável chamada df_emails, depois imprima as primeiras 10 linhas.

Para verificar se uma condição não é verdadeira ao filtrar um DataFrame, use o caractere ~ antes da condição (por exemplo, df[~df.method()]).

import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv')

df_emails = df_logs[~df_logs['email'].isna()]
print(df_emails.head(10))

'''
# -------------------------------------------------------------------------------------------------
#TAREFA 3
'''

A coluna 'source' mostra que muitas dessas visitas têm origem dos links de e-mails de marketing. No entanto, existem alguns valores NaN. Pode ser que visitas com endereços de e-mail, mas sem o valor de 'source', também sejam de links dos e-mails de marketing, porém a fonte não foi salva.

Verifique se há alguma linha em que ambas as colunas 'source' e 'email' têm valores ausentes. Se não houver nenhuma linha em que ambas as condições sejam verdadeiras, isso é um sinal de que os valores ausentes na coluna 'source' deveriam ser 'email'.

Para isso, filtre df_logs com a condição de que ambas as colunas 'email' e 'source' tenham valores ausentes. Atribua o resultado para uma variável chamada df_emails e a imprima.

import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv')

df_emails = df_logs[df_logs['email'].isna() & df_logs['source'].isna()]

print(df_emails)

'''
# -------------------------------------------------------------------------------------------------

#Variáveis quantitativas e categóricas
'''
As variáveis quantitativas têm valores numéricos que podemos usar para cálculos aritméticos. Coisas como altura, peso, idade e receita são exemplos de variáveis quantitativas. Em Python, essas grandezas costumam ser armazenadas como números inteiros ou de ponto flutuante.

Já as variáveis categóricas representam um conjunto de valores possíveis que uma observação específica pode ter. Coisas como cor, marca e modelo de um carro são exemplos de variáveis categóricas. Em Python, elas costumam ser armazenadas como strings, mas também podem ser valores booleanos ou até mesmo números inteiros.

Exemplos de valores inteiros categóricos são códigos postais ou rótulos numéricos que representam outros valores (por exemplo, 1 = vermelho, 2 = azul, etc.) De qualquer forma, não faz sentido realizar operações aritméticas com valores categóricos.

'''

#Preenchimento de valores categóricos ausentes
# -------------------------------------------------------------------------------------------------
#TAREFA 1
'''
Use replace() para substituir os valores ausentes na coluna 'source' pela string 'email'.
Verifique o seu trabalho chamando o método unique() na coluna 'source' e imprimindo os resultados.

import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv', keep_default_na=False)

df_logs['source'] = df_logs['source'].replace('', 'email')

print(df_logs['source'].unique())

'''
# -------------------------------------------------------------------------------------------------

#Tarefa 2
'''
Para calcular a taxa de conversão de cada fonte de tráfego, primeiro determine quantas visitas de cada fonte existem.

Para encontrar o número total de visitas de cada fonte de tráfego, use groupby() para agrupar dados pela coluna 'source', depois conte o número de valores na coluna 'user_id' do DataFrame agrupado. Atribua o resultado à variável visits e a imprima.

O pré-código já contém o que você fez para preencher os valores ausentes.
import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv', keep_default_na=False)
df_logs['source'] = df_logs['source'].replace('', 'email')

visits = df_logs.groupby('source')['user_id'].count()
print(visits)
'''
# -------------------------------------------------------------------------------------------------

#Tarefa 3
'''
A seguir, determine o número de visitas em que uma compra foi feita para cada fonte, calculando a soma da coluna 'purchase' para cada agrupamento de fonte. Depois disso, atribua os resultados à variável purchases e a imprima.
import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv', keep_default_na=False)
df_logs['source'] = df_logs['source'].replace('', 'email')

purchases = df_logs.groupby('source')['purchase'].sum()
print(purchases)
'''
# -------------------------------------------------------------------------------------------------

#Tarefa 4
'''
Calcule a taxa de conversão de cada fonte de tráfego, salve os resultados em conversion e a imprima. A taxa de conversão é a proporção de visitas em que uma compra foi feita. O pré-código tem as visitas e compras do exercício anterior.
import pandas as pd

df_logs = pd.read_csv('/datasets/visit_log.csv', keep_default_na=False)
df_logs['source'] = df_logs['source'].replace('', 'email')

visits = df_logs.groupby('source')['user_id'].count()
purchases = df_logs.groupby('source')['purchase'].sum()

conversion = purchases / visits
print(conversion)
'''
# -------------------------------------------------------------------------------------------------

# mean() e median() 
# são medidas de tendência central que podem ser usadas para resumir um conjunto de dados. A média é a soma de todos os valores dividida pelo número total de valores, enquanto a mediana é o valor do meio quando os dados estão ordenados. A média é sensível a valores extremos (outliers), enquanto a mediana é mais robusta a eles. Portanto, a escolha entre média e mediana depende da distribuição dos dados e da presença de outliers. Se os dados forem simétricos e não tiverem outliers, a média pode ser uma boa escolha. Se os dados forem assimétricos ou tiverem outliers, a mediana pode ser uma melhor representação do valor típico.


#TAREFA 1
'''
Calcular a idade média e a salvamos em uma variável chamada age_avg, depois a usamos para preencher os valores ausentes em 'age':
import pandas as pd

analytics_data = pd.read_csv('/datasets/web_analytics_data.csv')

age_avg = analytics_data['age'].mean()
print("Idade média:", age_avg)

analytics_data['age'] = analytics_data['age'].fillna(age_avg)
'''

#-------------------------------------------------------------------------------------------------
#TAREFA 2
'''
Comece dividindo os dados em dois DataFrames: um para visitas vindas de desktops e outro para visitas de dispositivos móveis. Atribua as visitas de desktop a uma variável chamada desktop_data e as visitas de aparelhos móveis a outra chamada mobile_data.

import pandas as pd

analytics_data = pd.read_csv('/datasets/web_analytics_data.csv')

age_avg = analytics_data['age'].mean()
analytics_data['age'] = analytics_data['age'].fillna(age_avg)

desktop_data = analytics_data[analytics_data['device_type'] == 'desktop']
mobile_data = analytics_data[analytics_data['device_type'] == 'mobile']
'''

#-------------------------------------------------------------------------------------------------
#TAREFA 3
'''
Use o tempo médio das visitas de desktop para preencher os valores ausentes da coluna 'time' de desktop_data e a média de tempo de visita de dispositivos móveis para preenchê-los em mobile_data.

desktop_avg = desktop_data['time'].mean()
mobile_avg = mobile_data['time'].mean()

Resposta:
desktop_data['time'] = desktop_data['time'].fillna(desktop_avg)
mobile_data['time'] = mobile_data['time'].fillna(mobile_avg)
'''

#DUPLICIDADE
'''
Precisamos ter a capacidade de analisar o conjunto de dados de uma só vez.
1.	VERIFICAR DUPLICIDADE
→ Verificar duplicidade com duplicated(): usar o método duplicated() com sum() para obter o número de valores duplicados em uma única coluna ou linhas duplicadas em um DataFrame
→ Verificar duplicidade com value_counts(): Esse método identifica todos os valores unívocos em uma coluna e calcula quantas vezes cada um aparece. Você pode aplicar esse método a um objeto Series para obter pares valor-frequência em ordem decrescente. As entradas mais frequentemente duplicadas podem ser encontradas no topo da lista.

2.  Converter tudo em minúsculoa (Você deve ter certeza de que a caixa alta das letras não é importante antes de transformar todas as strings em letras minúsculas.)
import pandas as pd
df = pd.DataFrame({'col_1': ['A', 'B', 'A', 'A'], 'col_2': [1, 2, 2, 1]})
df['col_1'] = df['col_1'].str.lower()

3. Mudar uma palavra específica nas linahs de uma coluna especifica
df = pd.read_csv('/datasets/file.csv')
df['NomeDaColuna'] = df['NomeDaColuna'].str.replace('Palavra no arquivo', 'palavra nova')

4. SAlvar resultado em nova coluna
Pode manter a coluna original e criar uma coluna adicional onde as strings foram modificadas. Por exemplo, você pode salvar o resultado da substituição feita na coluna 'item' em uma nova coluna chamada 'item_modified'
df = pd.read_csv('/datasets/file.csv')
df['column_modified'] = df['column_name'].str.replace('Old_Word', 'new_word')

REMOVER DUPLICIDADE:
Utilizar drop_duplicates()
'''
#----------------------------------------------------------------------------------------------------------------------------------------------------------
'''
Tarefa 1
Transforme os nomes dos modelos de celulares em letras minúsculas usando o método str.lower() e salve-os em uma nova coluna chamada 'item_lowercase', mas mantenha a coluna original 'item'.
Imprima as primeiras linhas da tabela atualizada e veja o que acontece.



df_stock = pd.read_csv('/datasets/phone_stock.csv')

df_stock['item_lowercase'] = df_stock['item'].str.lower()

print(df_stock.head())
'''
#----------------------------------------------------------------------------------------------------------------------------------------------------------

'''
Tarefa 2
Usando sua coluna recém-criada 'item_lowercase' e o método sum(), calcule o número total dos dois modelos de celulares:

'apple iphone xr 64gb'
'samsung galaxy a30 32gb'
Para contar o número de modelos de celulares Apple, filtre o DataFrame com base na coluna 'item_lowercase' para incluir apenas as linhas com 'apple iphone xr 64gb' como o valor. Em seguida, extraia a coluna 'count' do DataFrame filtrado e aplique o método sum() a ela. Armazene o número total de celulares Apple na variável apple.

Para celulares Samsung, siga o mesmo procedimento, com a única diferença sendo que o número total de celulares Samsung deve ser salvo na variável samsung.



import pandas as pd

df_stock = pd.read_csv('/datasets/phone_stock.csv')
df_stock['item_lowercase'] = df_stock['item'].str.lower()

apple = df_stock[df_stock['item_lowercase'] == 'apple iphone xr 64gb']['count'].sum()
samsung = df_stock[df_stock['item_lowercase'] == 'samsung galaxy a30 32gb']['count'].sum()

print("Número total de celulares Apple:", apple)
print("Número total de celulares Samsung:", samsung)
O pré-código já contém código para imprimir os resultados, então não o modifique.
'''

#----------------------------------------------------------------------------------------------------------------------------------------------------------
'''
Tarefa 3
Agora exclua as linhas com celulares duplicados chamando drop_duplicates() em df_stock. Precisamos excluir linhas com base apenas na coluna item_lowercase, então certifique-se de usar esse nome como valor para o parâmetro subset=.

Lembre-se de que, depois de remover duplicados, precisamos chamar o método reset_index() com o parâmetro drop=True. Isso nos permite corrigir a indexação e remover o índice antigo.

A propósito, você pode fazer tudo isso em apenas uma linha de código! Pode ser um pouco desafiador, mas pense em como pode fazer isso.

Seu resultado final deve ser atribuído de volta a df_stock. Imprima as primeiras linhas de df_stock quando terminar.
import pandas as pd

df_stock = pd.read_csv('/datasets/phone_stock.csv')
df_stock['item_lowercase'] = df_stock['item'].str.lower()

df_stock = df_stock.drop_duplicates(subset=['item_lowercase']).reset_index(drop=True)
print(df_stock.head())

'''

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------
'''
Tarefa 4
Vamos fazer algo muito legal! Não se preocupe, você tem tudo que precisa para isso, e nós vamos ajudar.

O pré-código inclui uma linha que você escreveu anteriormente para se livrar de duplicados, então agora temos o DataFrame df_stock sem duplicados. Seu objetivo é definir os valores corretos na coluna 'count' para as linhas em que 'item' é 'Apple iPhone XR 64GB' e 'Samsung Galaxy A30 32GB'.

Os valores que você vai definir já foram calculados anteriormente e estão armazenados nas variáveis apple e samsung no pré-código.

A melhor maneira de atualizar os valores na coluna 'count' é usar o atributo loc[], que pode substituir os valores em um determinado lugar.

Vamos dar uma olhada em df_stock após a remoção de duplicados para ilustrar como loc[] pode nos ajudar a atualizar valores:

Para atualizar o valor na primeira linha (índice 0) e a coluna count' para o modelo Apple iPhone, podemos usar loc[]. Passamos dois valores para loc[] para especificar o índice da linha e o nome da coluna e, em seguida, usamos o sinal = para definir o valor desejado:
exemplo: df_stock.loc[0,'count'] = 33

No exemplo anterior, o valor 33 foi definido, mas nós queremos definir o valor da variável apple que anteriormente calculamos e salvamos.

Esse foi um exemplo para Apple iPhone. Para Samsung, o procedimento é o mesmo, exceto que passamos diferentes valores para o atributo loc[].


import pandas as pd

df_stock = pd.read_csv('/datasets/phone_stock.csv')
df_stock['item_lowercase'] = df_stock['item'].str.lower()

apple = df_stock[df_stock['item_lowercase'] == 'apple iphone xr 64gb']['count'].sum()
samsung = df_stock[df_stock['item_lowercase'] == 'samsung galaxy a30 32gb']['count'].sum()

df_stock = df_stock.drop_duplicates(subset='item_lowercase').reset_index(drop=True)

# escreva seu código aqui (Use loc com os seguintes parâmetros: 0, 'count' )
df_stock.loc[0, 'count'] = apple
df_stock.loc[3, 'count'] = samsung
print(df_stock.head())
'''

'''
CASE
No código abaixo, lemos o conjunto e o armazenamos na variável df. Veja como ficam as primeiras linhas do conjunto de dados:
+---+------------+----------+-------+
|   | category   | product  | price |
+---+------------+----------+-------+
| 0 | cosmetics  | lipstick | 25.0  |
| 1 | cosmetics  | LIPSTIC  | 25.0  |
| 2 | tbc        | pacifier | 9.0   |
| 3 | hair care  | shampoo  | 12.0  |
| 4 | baby care  | diapers  | 34.0  |
+---+------------+----------+-------+

1º - criar dataframe
import pandas as pd
df = pd.read_csv('/datasets/products_data.csv')

2º - Conhecer o conjunto de dados
# informação geral
print(df.info())

#contagem de valores ausentes
print(df.isna().sum())

# mostrar as primeiras linhas do dataframe
print(df.head())

# mostrar 10 linhas aleatórias do dataframe
print(df.sample(10, random_state=42))

# mostrar linhas duplicadas
print(df[df.duplicated()])

3º - ao encontrar as colunas que tem  dados ausentes
# ver as através das colunas as linhas que tem dados ausentes
# Já identificamos a presença deles na coluna 'price' criando um objeto Series de valores booleanos e armazenando-o na variável mis_booleans.
mis_booleans = df['price'].isna()

# Agora use essa variável para filtrar o DataFrame original, extraindo as linhas que contêm valores ausentes, e salve o resultado da filtragem na variável mis_rows. Imprima o resultado.
mis_rows = df[mis_booleans]
print(mis_rows)

4º - preencher os valores ausentes (calcular a média e preencher os valores ausentes com a média)
# Agrupe os dados pela coluna 'category' e extraia a coluna 'price'e aplique um método apropriado para calcular o valor médio de preço de cada categoria e salve-o na variável avg_per_category.
avg_per_category = df.groupby('category')['price'].mean()

print(avg_per_category)
saida:
category
baby care    34.000000
cosmetics    22.666667
hair care    16.500000
tbc           9.000000
Name: price, dtype: float64

# Está quase tudo pronto para preencher o valor ausente. Para fazer isso: Extraia o preço médio da categoria que nos interessa (aquela a que pertence uma linha com o valor ausente, ou seja, 'hair care'). Para fazer isso, faça a indexação de um objeto Series usando um número de índice e salve na variável mean_val. Observação: se você precisa encontrar o índice necessário, procure-o no resultado da tarefa anterior.
Imprima mean_val.
mean_val = avg_per_category[2]
print(mean_val)

# Agora é hora de substituir o valor ausente por uma média na sua categoria. Em Python, você pode usar o atributo loc[] para fazer isso. Comece localizando a linha que contém o valor que você quer substituir:
    category      product  price
7  hair care  conditioner    NaN

#  Em seguida, passe o índice apropriado e o nome da coluna para loc[] e use o caractere = para definir o valor desejado. Você pode determinar o índice e o nome da coluna a serem usados em loc[] examinando as linhas que contêm o valor ausente. Quando terminar, imprima a variável df.
df.loc[7, 'price'] = mean_val
print(df)

5ª - Duplicados
# o nosso conjunto de dados tem problemas, incluindo duplicados. Para identificar os duplicados, aplicamos a função value_counts() à coluna 'product':
print(df['product'].value_counts())
product
lipstic        1
LIPSTIC        1
pacifier       1
shampoo        1
diapers        1
lotion         1
hair gel       1
conditioner    1
Name: count, dtype: int64

# percebemos que 'lipstic' e 'LIPSTIC' aparecem na coluna como valores separados. Para lidar com isso, recomendamos criar uma nova coluna em que todos os valores estejam em minúsculas, para garantir a consistência. Substitua a coluna 'product' por uma versão em letras minúsculas e imprima novamente.
df['product'] = df['product'].str.lower()
print(df['product'])

0        lipstic
1        lipstic
2       pacifier
3        shampoo
4        diapers
5         lotion
6       hair gel
7    conditioner
Name: product, dtype: object

# Por fim, vamos lidar com os duplicados. Depois de converter os valores da coluna 'product' para minúsculas, o conjunto de dados está assim:
+---+------------+-------------+-------+
|   | category   | product     | price |
+---+------------+-------------+-------+
| 0 | cosmetics  | lipstick    | 25.0  |
| 1 | cosmetics  | LIPSTIC     | 25.0  |
| 2 | tbc        | pacifier    | 9.0   |
| 3 | hair care  | shampoo     | 12.0  |
| 4 | baby care  | diapers     | 34.0  |
| 5 | cosmetics  | lotion      | 18.0  |
| 6 | hair care  | hair gel    | 21.0  |
| 7 | hair care  | conditioner | 16.5  |
+---+------------+-------------+-------+

# As linhas com os índices 0 e 1 são duplicados óbvios. Vamos descartá-las. Não se esqueça de redefinir os índices depois de descartar as linhas. Assim que terminar, imprima o DataFrame inteiro.
df = df.drop_duplicates(subset='product').reset_index(drop=True)
print(df)


PERGUNTA:
Vamos praticar como trabalhar com duplicados mais um pouco usando outro exemplo. Agora você está analisando dados sobre as vendas de carros Bentley para clientes diferentes e quer categorizá-los por cidade. O value_counts() na coluna de city retorna o seguinte:
New Your    1034
London      543
Paris       345
LONDON      32
 London     1
 Como você trata os valores de city?
 Reposta: Removo o espaço de London (com um espaço na frente) e converto todos os "Londons" para que a primeira letra fique maiúscula.

# Por fim, observamos anteriormente que há um valor 'tbc' na coluna 'category'. Confira como é esta linha:
    category    product     price
1       tbc    pacifier     9.0

# Vamos usar o método replace() para definir um valor apropriado aqui. Está claro que o produto 'pacifier' (chupeta) pertence à categoria 'baby care' (produtos para bebês) que temos no conjunto de dados. Depois de substituir o valor, imprima o DataFrame. use também o método str()
df['category'] = df['category'].str.replace('tbc', 'baby care')
print(df)

'''

'''
Capítulo 4 
Como especialista de dados, você vai trabalhar com grandes conjuntos: às vezes, eles terão milhões ou até bilhões de linhas. No entanto, geralmente será necessário trabalhar apenas com uma pequena porção do conjunto de dados completo.

Para encontrar as informações relevantes, você terá que selecionar os critérios apropriados para filtrar o conjunto. Depois, você poderá processar e analisar esses subconjuntos menores para explorar as questões de interesse de sua pesquisa.

Neste capítulo, vamos usar conjuntos de dados reais para te ensinar habilidades de filtragem mais avançadas. Ao final deste capítulo, você vai:

entender como índices funcionam em DataFrames e objetos Series;
aprender a indexar DataFrames usando loc[] e iloc[];
ser capaz de filtrar DataFrames escrevendo strings de consulta com o método query() e com base em condições lógicas complexas;
ser capaz de filtrar e substituir valores ao mesmo tempo usando o método where().
Serão necessárias cerca de 2 horas para concluir este capítulo. Você está com tudo pronto para se tornar um mestre da filtragem? Vamos lá!

4.1 - Índices em DataFrames e Series
# criar um objeto Series para demonstrar:
oceans = pd.Series(['Pacific', 'Atlantic', 'Indian', 'Southern', 'Arctic'])
print(oceans)

0     Pacific
1    Atlantic
2      Indian
3    Southern
4      Arctic
dtype: object


import pandas as pd
oceans = pd.Series(['Pacific', 'Atlantic', 'Indian', 'Southern', 'Arctic'])
print(oceans.index)
RangeIndex(start=0, stop=5, step=1) 

print(type(oceans.index)) # quando o index é o padrão do pandas a saida é assim tipo Rangeindex, se o index for definido pelo usuário a saída é diferente, como veremos mais adiante.
<class 'pandas.core.indexes.range.RangeIndex'>

Explicação do RangeIndex:
O tipo RangeIndex tem três parâmetros: start=, stop= e step=.

start= é o primeiro índice de um objeto Series ou um DataFrame.
stop= é o último índice. Como você pode ver, ele não está incluído em um objeto Series ou DataFrame.
step= é o passo dado ao mover do primeiro índice ao último. Por padrão, é 1.

# vamos definir os valores de índice usando uma lista de números inteiros de 1 a 5. Para isso, atribuímos a nossa lista de números ao atributo index de oceans:
oceans.index = [1, 2, 3, 4, 5]

print(oceans.index)
Int64Index([1, 2, 3, 4, 5], dtype='int64')

print(type(oceans.index))
<class 'pandas.core.indexes.numeric.Int64Index'>

# também podemos 
oceans = pd.Series(['Pacific', 'Atlantic', 'Indian', 'Southern', 'Arctic'],
                   index=[1, 2, 3, 4, 5])

print(oceans.index)
#Int64Index([1, 2, 3, 4, 5], dtype='int64')
print(type(oceans.index))
#<class 'pandas.core.indexes.numeric.Int64Index'>

#vamos definir os valores de índice como strings e ver qual tipo de dados teremos no índice:
oceans = pd.Series(['Pacific', 'Atlantic', 'Indian', 'Southern', 'Arctic'],
                   index=['A', 'B', 'C', 'D', 'E'])

print(oceans)
print()
print(oceans.index)
print(type(oceans.index))

# A     Pacific
# B    Atlantic
# C      Indian
# D    Southern
# E      Arctic
# dtype: object

# Index(['A', 'B', 'C', 'D', 'E'], dtype='object')
# <class 'pandas.core.indexes.base.Index'>


#REVISÃO SOBRE loc[]

#criando um DataFrame:


import pandas as pd

states  = ['Alabama', 'Alaska', 'Arizona', 'Arkansas']
flowers = ['Camellia', 'Forget-me-not', 'Saguaro cactus blossom', 'Apple blossom']
insects = ['Monarch butterfly', 'Four-spotted skimmer dragonfly', 'Two-tailed swallowtail', 'European honey bee']
index   = ['state 1', 'state 2', 'state 3', 'state 4']

df = pd.DataFrame({'state': states, 'flower': flowers, 'insect': insects}, index=index)

print(df)
#          state              flower                   insect
# state 1   Alabama           Camellia                 Monarch butterfly
# state 2    Alaska           Forget-me-not            Four-spotted skimmer dragonfly
# state 3   Arizona           Saguaro cactus blossom   Two-tailed swallowtail
# state 4  Arkansas           Apple blossom            European honey bee

Podemos acessar elementos do DataFrame com loc[] passando valores de índice e nomes de colunas, como df.loc[index_value, col_name]. Assim, veja como podemos obter o inseto do estado de Arkansas:

print(df.loc['state 4', 'insect'])
#European honey bee

# Também podemos usar loc[] para obter vários elementos como um objeto Series ou outro DataFrame. Para obter vários elementos, tudo o que você precisa fazer é passar para loc[] uma lista de índices e uma lista de colunas da seguinte maneira: df.loc[[index_value_1, index_value_1], [col_name_1, col_name_2]]

filtered_df = df.loc[["state 1", "state 3"],['flower', 'insect']]
print(filtered_df)
#                         flower                  insect
#state 1                Camellia       Monarch butterfly
#state 3  Saguaro cactus blossom  Two-tailed swallowtail

usar indexação para obter um intervalo de índices para uma única coluna. Para fazer isso, precisamos apenas especificar o primeiro e o último índice separados por um caractere :. Aqui está um exemplo que retorna as flores dos três primeiros índices de um DataFrame:

print(df.loc['state 1': 'state 3', 'flower'])
# state 1                  Camellia
# state 2             Forget-me-not
# state 3    Saguaro cactus blossom
# Name: flower, dtype: object

#De forma parecida, você pode selecionar várias colunas, bem como vários índices:

print(df.loc['state 1': 'state 3', 'flower': 'insect'])
#                         flower                          insect
# state 1                Camellia               Monarch butterfly
# state 2           Forget-me-not  Four-spotted skimmer dragonfly
# state 3  Saguaro cactus blossom          Two-tailed swallowtail


#obter apenas a coluna 'insect de todos os estados, exceto Alabama. 
df.loc['state 2':, 'insect']

#tabela de comandos de sintaxe de loc[]:
#+-------------------------------------------+----------------------------------+
#| Tipo                                      | Exemplo                         |
#+-------------------------------------------+----------------------------------+
#| Uma célula                                | .loc['state 3', 'flower']       |
#| Uma coluna                                | .loc[:, 'state']                |
#| Múltiplas colunas                         | .loc[:, ['flower', 'insect']]   |
#| Múltiplas colunas consecutivas (fatia)    | .loc[:, 'state':'insect']       |
#| Uma linha                                 | .loc['state 1']                 |
#| Todas as linhas, começando                | .loc['state 2':]                |
#| com a linha especificada                  |                                  |
#| Todas as linhas, até a linha              | .loc[:'state 3']                |
#| especificada                              |                                  |
#| Múltiplas linhas consecutivas (fatia)     | .loc['state 2':'state 4']       |
#+-------------------------------------------+----------------------------------+


#Indexação usando iloc[]
#Enquanto loc[] usa rótulos de índices e colunas para acessar elementos, iloc[] usa números inteiros para designar as posições dos elementos que você deseja obter.
#Dataframe
#            state                  flower                          insect
#state 1   Alabama                Camellia               Monarch butterfly
#state 2    Alaska           Forget-me-not  Four-spotted skimmer dragonfly
#state 3   Arizona  Saguaro cactus blossom          Two-tailed swallowtail
#state 4  Arkansas           Apple blossom              European honey bee

print(df.iloc[3, 2])
#European honey bee

#no loc: df.loc[['state 1', 'state 3'], ['flower', 'insect']]
#no iloc: df.iloc[[0, 2], [1:]]
#                          flower                  insect
# state 1                Camellia       Monarch butterfly
# state 3  Saguaro cactus blossom  Two-tailed swallowtail

#A propósito, você também pode usar indexação negativa. Aqui está um exemplo que seleciona a última coluna (que tem o índice Python de -1) e a primeira e a terceira linhas (os índices Python 0 e 2):

print(df.iloc[[0, 2], -1])
#state 1         Monarch butterfly
#state 3    Two-tailed swallowtail
#Name: insect, dtype: object

#Alteração do índice de um DataFrame usando o método set_index()

df = df.set_index('state') # substitui o índice padrão por uma coluna do DataFrame, nesse caso a coluna 'state'
print(df)
#                           flower                          insect
# state                                                           
# Alabama                 Camellia               Monarch butterfly
# Alaska             Forget-me-not  Four-spotted skimmer dragonfly
# Arizona   Saguaro cactus blossom          Two-tailed swallowtail
# Arkansas           Apple blossom              European honey bee

print(df.index)
# Index(['Alabama', 'Alaska', 'Arizona', 'Arkansas'], dtype='object', name='state')

#O nome da coluna state será inserido como indice zero, para que isso não ocorra utilize o comando abaixo

df.index.name = None
print(df)
#                           flower                          insect
# Alabama                 Camellia               Monarch butterfly
# Alaska             Forget-me-not  Four-spotted skimmer dragonfly
# Arizona   Saguaro cactus blossom          Two-tailed swallowtail
# Arkansas           Apple blossom              European honey bee
print(df.index)
# Index(['Alabama', 'Alaska', 'Arizona', 'Arkansas'], dtype='object')


#Filtragem com strings de consulta e o método query()
No data frame df = pd.read_csv('/datasets/vg_sales.csv') temos a seguinte saida para df.head() e df.info():
+---------------------------+----------+-----------------+--------------+-----------+-----------+----------+----------+----------+--------------+------------+
| name                      | platform | year_of_release | genre        | publisher | developer | na_sales | eu_sales | jp_sales | critic_score | user_score |
+---------------------------+----------+-----------------+--------------+-----------+-----------+----------+----------+----------+--------------+------------+
| Wii Sports                | Wii      | 2006.0          | Sports       | Nintendo  | Nintendo  | 41.36    | 28.96    | 3.77     | 76.0         | 8.0        |
| Super Mario Bros.         | NES      | 1985.0          | Platform     | Nintendo  | NaN       | 29.08    | 3.58     | 6.81     | NaN          | NaN        |
| Mario Kart Wii            | Wii      | 2008.0          | Racing       | Nintendo  | Nintendo  | 15.68    | 12.76    | 3.79     | 82.0         | 8.3        |
| Wii Sports Resort         | Wii      | 2009.0          | Sports       | Nintendo  | Nintendo  | 15.61    | 10.93    | 3.28     | 80.0         | 8.0        |
| Pokemon Red/Pokemon Blue  | GB       | 1996.0          | Role-Playing | Nintendo  | NaN       | 11.27    | 8.89     | 10.22    | NaN          | NaN        |
+---------------------------+----------+-----------------+--------------+-----------+-----------+----------+----------+----------+--------------+------------+


DataFrame Info
==============

+-----------------+--------+------------+----------+
| Column          | NonNull| Dtype      | Missing  |
+-----------------+--------+------------+----------+
| name            | 16717  | object     | 0        |
| platform        | 16717  | object     | 0        |
| year_of_release | 16448  | float64    | 269      |
| genre           | 16717  | object     | 0        |
| publisher       | 16663  | object     | 54       |
| developer       | 10096  | object     | 6621     |
| na_sales        | 16717  | float64    | 0        |
| eu_sales        | 16717  | float64    | 0        |
| jp_sales        | 16717  | float64    | 0        |
| critic_score    | 8137   | float64    | 8580     |
| user_score      | 7590   | float64    | 9127     |
+-----------------+--------+------------+----------+

Total de registros: 16.717
Total de colunas:   11
Uso de memória:     ~1.4 MB

Há muitas colunas no conjunto de dados. Muitas delas são autoexplicativas, mas vamos detalhar algumas daquelas que talvez não sejam:

'platform': é o console para o qual o jogo foi lançado
'xx_sales': são as vendas para a América do Norte (NA), Europa (EU) e Japão (JP) em milhões de dólares
'critic_score': é a nota de 0 a 100 dada ao jogo pelos críticos
'user_score': é a nota de 0 a 100 dada ao jogo pelos consumidores


Vamos filtrar os dados de forma que apenas selecionemos os jogos cujas vendas no Japão foram de pelo menos um milhão de dólares:
mask = df['jp_sales'] >= 1
print(df[mask][['name', 'jp_sales']])

Temos a seguinte saída:
+------+----------------------------------------------+----------+
| idx  | name                                         | jp_sales |
+------+----------------------------------------------+----------+
| 0    | Wii Sports                                   | 3.77     |
| 1    | Super Mario Bros.                            | 6.81     |
| 2    | Mario Kart Wii                               | 3.79     |
| 3    | Wii Sports Resort                            | 3.28     |
| 4    | Pokemon Red/Pokemon Blue                     | 10.22    |
| ...  | ...                                          | ...      |
| 1970 | Tag Team Match M.U.S.C.L.E.                  | 1.05     |
| 1971 | Derby Stallion 96                            | 1.04     |
| 1972 | Adventure Island                             | 1.05     |
| 2051 | Oshare Majo Love and Berry: DS Collection    | 1.01     |
| 2065 | Jissen Pachi-Slot Hisshouhou: Hokuto no Ken  | 1.00     |
+------+----------------------------------------------+----------+

[243 rows x 2 columns]

No código acima, a variável mask contém um objeto Series com valores True e False. True indica que um valor na coluna 'jp_sales' tem vendas iguais ou maiores que um milhão de dólares, enquanto False indica vendas abaixo desse valor.
Em seguida, usamos essa máscara para filtrar o DataFrame original com df[mask] e selecionar duas colunas de interesse: ['name', 'jp_sales'].
Para simplificar, estamos visualizando apenas as colunas 'name' e 'jp_sales'. É claro, poderíamos ter feito isso sem criar a variável mask e simplesmente colocado a expressão de máscara na nossa linha de filtragem no código. Aqui está como isso seria:  print(df[df['jp_sales'] >= 1][['name', 'jp_sales']])

# filtragem usando o método query()
print(df.query("jp_sales > 1")[['name', 'jp_sales']])

Para filtrar usando query() com base nas comparações de strings, você precisa colocar a string entre aspas. Por exemplo, vamos selecionar apenas os jogos publicados pela Nintendo:
print(df.query("publisher == 'Nintendo'")[['name', 'publisher']])

#                        name publisher
# 0                Wii Sports  Nintendo
# 1         Super Mario Bros.  Nintendo
# 2            Mario Kart Wii  Nintendo
# 3         Wii Sports Resort  Nintendo
# 4  Pokemon Red/Pokemon Blue  Nintendo

#TAREFA 1
Agora use query() para filtrar os dados. Mantenha apenas as linhas em que as colunas 'publisher' e 'developer' têm os mesmos valores. Seu objetivo é verificar a igualdade entre as duas colunas. Para isso, selecione o operador lógico que faz isso.

A variável cols, que já está presente no pré-código, especifica as colunas que queremos selecionar do resultado da consulta. Para selecionar apenas as colunas de interesse, use a variável cols imediatamente após o método query(). Aqui está a sintaxe: df.query(...)[cols].

Por fim, atribua o resultado a uma variável chamada df_filtered e imprima as 5 primeiras linhas.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

cols = ['name', 'publisher', 'developer']

df_filtered = df.query("publisher == developer")[cols]
print(df_filtered.head())

# Filtragem usando o método isin()

import pandas as pd
df = pd.read_csv('/datasets/vg_sales.csv')
handhelds = ['3DS', 'DS', 'GB', 'GBA', 'PSP']
print(df[df['platform'].isin(handhelds)][['name', 'platform']])


#                                                     name platform
# 4                               Pokemon Red/Pokemon Blue       GB
# 5                                                 Tetris       GB
# 6                                  New Super Mario Bros.       DS
# 10                                            Nintendogs       DS
# 11                                         Mario Kart DS       DS
# ...                                                  ...      ...
# 16702                           Mezase!! Tsuri Master DS       DS
# 16703  Eiyuu Densetsu: Sora no Kiseki Material Collec...      PSP
# 16706                                           Plushees       DS
# 16710                 Woody Woodpecker in Crazy Castle 5      GBA
# 16715                                   Spirits & Spells      GBA

# [4801 rows x 2 columns]

df['platform'].isin(handhelds) verifica se os valores na coluna 'platform' são iguais a um dos valores da lista handhelds, que representa os consoles portáteis.
df[df['platform'].isin(handhelds)] filtra o DataFrame mantendo apenas as linhas retornadas como resultado da verificação da igualdade que executamos na etapa anterior.
Por fim, selecionamos apenas duas colunas do DataFrame filtrado: ['name', 'platform'] descartando o resto das colunas. Lembre-se de que usamos colchetes duplos para selecionar várias colunas, por isso o código acima tem [['name', 'platform']].
Poderíamos ter feito a mesma filtragem verificando se 'platform' era igual a '3DS' ou 'DS' ou 'GB', etc. Usar isin() é muito mais conveniente quando temos muitas condições para verificar. Imagine se quiséssemos verificar a existência em uma lista com dezenas ou centenas de valores!

podemos filtrar o DataFrame original extraindo apenas as linhas em que os valores na coluna 'platform' não estão na lista handhelds:

print(df[~df['platform'].isin(handhelds)][['name', 'platform']])

#comando anterior:
print(df[df['platform'].isin(handhelds)][['name', 'platform']])

#                                                                                                     name platform
# 0                                            Wii Sports      Wii
# 1                                     Super Mario Bros.      NES
# 2                                        Mario Kart Wii      Wii
# 3                                     Wii Sports Resort      Wii
# 7                                              Wii Play      Wii
# ...                                                 ...      ...
# 16711  SCORE International Baja 1000: The Official Game      PS2
# 16712                     Samurai Warriors: Sanada Maru      PS3
# 16713                                  LMA Manager 2007     X360
# 16714                           Haitaka no Psychedelica      PSV
# 16716                               Winning Post 8 2016      PSV

# [11916 rows x 2 columns]


#Filtragem usando a query
Também podemos verificar a existência de algo usando o método query() com a palavra-chave in na string de consulta.

Vamos ver como isso funciona em uma filtragem igual à anterior:
print(df.query("platform in @handhelds")[['name', 'platform']])

#sem query:
#print(df[df['platform'].isin(handhelds)][['name', 'platform']])

Como alternativa, você pode encontrar as linhas que não estão na lista usando a palavra-chave not in:

print(df.query("platform not in @handhelds")[['name', 'platform']])

Como a variável handhelds é externa ao DataFrame, temos que iniciá-la com o símbolo @ na string de consulta. Caso contrário, a pandas vai tentar encontrar uma coluna chamada 'handhelds' e vai exibir um erro quando não conseguir encontrá-la.

Tarefa 1
Imprima uma lista de todos os gêneros únicos no conjunto de dados chamando o método unique() na coluna 'genre'.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

unique_genres = df['genre'].unique()
print(unique_genres)
#['Sports' 'Platform' 'Racing' 'Role-Playing' 'Puzzle' 'Misc' 'Shooter'
 'Simulation' 'Action' 'Fighting' 'Adventure' 'Strategy']

 Tarefa 2
No pré-código, você tem duas variáveis:

cols, que contém as colunas de interesse: 'name' e 'genre'.
s_genres, que é uma lista de gêneros começando com a letra "S".
Seu objetivo é usar o método isin() com a lista dada s_genres para filtrar o DataFrame df de maneira a manter apenas as linhas onde o gênero de jogo não comece com a letra "S".

Depois de filtrar o DataFrame, use a variável cols para selecionar apenas as colunas 'name' e 'genre' e atribuir o resultado a uma variável chamada df_filtered. Por fim, imprima.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

cols = ['name', 'genre']
s_genres = ['Shooter', 'Simulation', 'Sports', 'Strategy']

df_filtered = df[~df['genre'].isin(s_genres)][cols]
print(df_filtered)

#                                                    name         genre
# 1                                     Super Mario Bros.      Platform
# 2                                        Mario Kart Wii        Racing
# 4                              Pokemon Red/Pokemon Blue  Role-Playing
# 5                                                Tetris        Puzzle
# 6                                 New Super Mario Bros.      Platform
# ...                                                 ...           ...
# 16710                Woody Woodpecker in Crazy Castle 5      Platform
# 16711  SCORE International Baja 1000: The Official Game        Racing
# 16712                     Samurai Warriors: Sanada Maru        Action
# 16714                           Haitaka no Psychedelica     Adventure
# 16715                                  Spirits & Spells      Platform

# [11489 rows x 2 columns]

Tarefa 3
Filtre todos os gêneros que não começam com "S" novamente, mas desta vez faça isso usando o método query(). Você vai precisar usar a palavra-chave not in na string de consulta para fazer isso. Use cols para selecionar apenas as colunas 'name' e 'genre' e atribua o resultado a uma variável chamada df_filtered. Por fim, imprima.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

cols = ['name', 'genre']
s_genres = ['Shooter', 'Simulation', 'Sports', 'Strategy']

# escreva seu código aqui
df_filtered = df.query("genre not in @s_genres")[cols]

print(df_filtered)

#                                                    name         genre
# 1                                     Super Mario Bros.      Platform
# 2                                        Mario Kart Wii        Racing
# 4                              Pokemon Red/Pokemon Blue  Role-Playing
# 5                                                Tetris        Puzzle
# 6                                 New Super Mario Bros.      Platform
# ...                                                 ...           ...
# 16710                Woody Woodpecker in Crazy Castle 5      Platform
# 16711  SCORE International Baja 1000: The Official Game        Racing
# 16712                     Samurai Warriors: Sanada Maru        Action
# 16714                           Haitaka no Psychedelica     Adventure
# 16715                                  Spirits & Spells      Platform

# [11489 rows x 2 columns]

#Uso de estruturas de dados externas para filtrar DataFrames
Para ilustrar o papel de índices na filtragem, vamos criar nossos próprios DataFrames neste capítulo. Vamos revisar brevemente como usar uma lista externa para filtrar o nosso DataFrame com query(). Para descobrir se os valores da coluna 'a' estão na lista our_list, vamos escrever a consulta "a in @our_list" (a em @our_list).

import pandas as pd

our_list = [2, 5, 10]
df = pd.DataFrame(
    {
        'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)
print(df)
print()
print(our_list)
print()
print(df.query("a in @our_list"))

#     a  b  c
# 0   2  5  X
# 1   3  4  Y
# 2  10  3  Y
# 3  11  2  Y
# 4  12  1  Z

# [2, 5, 10]

#     a  b  c
# 0   2  5  X
# 2  10  3  Y

#Filtragem com um dicionário
Vamos criar um dicionário e atribuí-lo à variável our_dict. Para verificar a presença dos valores da coluna 'a' entre os valores do dicionário, precisamos usar o método values() do dicionário na consulta "a in @our_dict.values()":
our_dict = {0: 10, 3: 11, 12: 12}
df = pd.DataFrame(
    {
        'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)
print(df)
print()
print(our_dict)
print()
print(df.query("a in @our_dict.values()"))

    a  b  c
0   2  5  X
1   3  4  Y
2  10  3  Y
3  11  2  Y
4  12  1  Z

{0: 10, 3: 11, 12: 12}

    a  b  c
2  10  3  Y
3  11  2  Y
4  12  1  Z


#     a  b  c
# 0   2  5  X
# 1   3  4  Y
# 2  10  3  Y
# 3  11  2  Y
# 4  12  1  Z

# {0: 10, 3: 11, 12: 12}

#     a  b  c
# 1   3  4  Y
# 4  12  1  Z

#Filtragem com um objeto Series
 Da mesma forma que dicionários armazenam pares chave-valor, objetos Series armazenam pares índice-valor. Entretanto, os valores para objetos Series são verificados por padrão.

A consulta "a in @our_series" verifica a presença de valores na coluna 'a' entre os valores de our_series em vez de entre os índices.

our_series = pd.Series([10, 11, 12])
df = pd.DataFrame(
    {
        'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)
print(df)
print()
print(our_series)
print()
print(df.query("a in @our_series"))

#     a  b  c
# 0   2  5  X
# 1   3  4  Y
# 2  10  3  Y
# 3  11  2  Y
# 4  12  1  Z

# 0    10
# 1    11
# 2    12
# dtype: int64

#     a  b  c
# 2  10  3  Y
# 3  11  2  Y
# 4  12  1  Z

Se precisarmos verificar se os valores da coluna 'a' estão presentes entre os valores de índice do Series, então teremos que usar o atributo index: "a in @our_series.index".


Terfa
Use o atributo index de our_series abaixo para escrever uma consulta que filtra df para manter apenas as linhas onde os valores na coluna 'c' também estão entre os índices de our_series. Imprima o resultado.

import pandas as pd

our_series = pd.Series([10, 11, 12], index=['X', 'Y', 'T'])
df = pd.DataFrame(
    {
        'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)

# escreva seu código aqui
print(df.query("c in @our_series.index"))

#    a  b  c
#0   2  5  X
#1   3  4  Y
#2  10  3  Y
#3  11  2  Y


#Filtragem com um DataFrame
Também podemos usar um DataFrame externo para filtrar os dados de duas maneiras:

Filtrar usando seus valores de índice
Filtrar usando valores em colunas específicas
Para uma filtragem com base na inclusão entre os índices de um DataFrame externo, simplesmente fazemos a verificação da mesma maneira que fizemos para os índices de um objeto Series: acessamos o atributo index na consulta.

Vamos criar um DataFrame externo chamado our_df com valores de índice definidos pela lista ['Z', 'X', 'P']. Podemos então verificar a inclusão dos valores da coluna 'c' nos índices de our_df
    'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)
our_df = pd.DataFrame(
    {
        'a1': [2, 4, 6],
        'b1': [3, 2, 2],
        'c1': ['A', 'B', 'C'],
    },
    index=['Z', 'X', 'P']
)

print(df)
print()
print(our_df)
print()
print(df.query("c in @our_df.index"))

#     a  b  c
# 0   2  5  X
# 1   3  4  Y
# 2  10  3  Y
# 3  11  2  Y
# 4  12  1  Z

#    a1  b1 c1
# Z   2   3  A
# X   4   2  B
# P   6   2  C

#     a  b  c
# 0   2  5  X
# 4  12  1  Z

Para verificar se os valores de uma coluna do DataFrame que queremos filtrar (neste caso, df) também estão presentes em uma coluna de um DataFrame externo (our_df), também precisamos especificar a coluna externa na consulta usando a notação de ponto.

A consulta "a in @our_df.a1" verifica se algum valor da coluna 'a' de df está presente na coluna 'a1' de our_df.

Podemos usar a notação de ponto para acessar as colunas de um DataFrame como atributos em vez da notação de colchetes, então our_df['a1'] é equivalente a our_df.a1. No entanto, em strings de consulta, apenas a notação de ponto funciona.

#TAREFA
Use o que acabou de aprender para filtrar df de forma que você mantenha apenas as linhas nas quais os valores da coluna 'a' também estão presentes na coluna 'b1' do DataFrame externo our_df. Imprima o resultado.

import pandas as pd

df = pd.DataFrame(
    {
        'a': [2, 3, 10, 11, 12],
        'b': [5, 4, 3, 2, 1],
        'c': ['X', 'Y', 'Y', 'Y', 'Z'],
    }
)
our_df = pd.DataFrame(
    {
        'a1': [2, 4, 6],
        'b1': [3, 2, 2],
        'c1': ['A', 'B', 'C'],
    },
    index=['Z', 'X', 'P']
)

# escreva seu código aqui
print(df.query("a in @our_df.b1"))
#    a  b  c
# 0  2  5  X
# 1  3  4  Y


#Filtragem com base em várias condições
Nesse caso, não podemos usar operadores lógicos, como and, or ou not nas expressões de filtragem. Em vez disso, temos que usar as versões que comparam bit a bit: &, | e ~, respectivamente.

Vamos voltar ao conjunto de dados de vendas de videogames.

Digamos que queremos verificar todos os jogos de Wii que não são de esporte:

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')
df['user_score'] = pd.to_numeric(df['user_score'], errors='coerce')

print(df[(df['platform'] == 'Wii') & ~(df['genre'] == 'Sports')].head())

#                          name platform  year_of_release     genre publisher  developer  na_sales  eu_sales  jp_sales  critic_score  user_score
# 2              Mario Kart Wii      Wii           2008.0    Racing  Nintendo   Nintendo     15.68     12.76      3.79          82.0         8.3
# 7                    Wii Play      Wii           2006.0      Misc  Nintendo   Nintendo     13.96      9.18      2.93          58.0         6.6
# 8   New Super Mario Bros. Wii      Wii           2009.0  Platform  Nintendo   Nintendo     14.44      6.94      4.70          87.0         8.4
# 39    Super Smash Bros. Brawl      Wii           2008.0  Fighting  Nintendo  Game Arts      6.62      2.55      2.66          93.0         8.9
# 49         Super Mario Galaxy      Wii           2007.0  Platform  Nintendo   Nintendo      6.06      3.35      1.20          97.0         8.9 


#Agora vamos explorar uma condição "or" (ou) obtendo todos os jogos que superaram $1 milhão em vendas em pelo menos uma das três regiões:
print(df[(df['na_sales'] >= 1) | (df['eu_sales'] >= 1) | (df['jp_sales'] >= 1)].head())
#                        name platform  year_of_release         genre publisher  developer  na_sales  eu_sales  jp_sales  critic_score  user_score
# 0                Wii Sports      Wii           2006.0        Sports  Nintendo  Nintendo     41.36     28.96      3.77          76.0         8.0
# 1         Super Mario Bros.      NES           1985.0      Platform  Nintendo       NaN     29.08      3.58      6.81           NaN         NaN
# 2            Mario Kart Wii      Wii           2008.0        Racing  Nintendo  Nintendo     15.68     12.76      3.79          82.0         8.3
# 3         Wii Sports Resort      Wii           2009.0        Sports  Nintendo  Nintendo     15.61     10.93      3.28          80.0         8.0
# 4  Pokemon Red/Pokemon Blue       GB           1996.0  Role-Playing  Nintendo       NaN     11.27      8.89     10.22           NaN         NaN


#TAREFA:
#Agora é sua vez de tentar. Filtre df de modo que você obtenha apenas os jogos lançados nos anos 80. Atribua o resultado a uma variável chamada df_filtered e depois imprima as primeiras 5 linhas.

df_filtered = df[df['year_of_release'].between(1980, 1989)]
print(df_filtered.head())

#Múltiplas condições com query()
Também podemos filtrar com base em várias condições escrevendo strings de consulta para o método query(). Vamos filtrar os dados para obter apenas os jogos de Wii que não sejam de esportes, mas desta vez usando uma string de consulta:
print(df.query("platform == 'Wii' and genre != 'Sports'").head())
#                          name platform  year_of_release     genre publisher  developer  na_sales  eu_sales  jp_sales  critic_score  user_score
# 2              Mario Kart Wii      Wii           2008.0    Racing  Nintendo   Nintendo     15.68     12.76      3.79          82.0         8.3  
# 7                    Wii Play      Wii           2006.0      Misc  Nintendo   Nintendo     13.96      9.18      2.93          58.0         6.6  
# 8   New Super Mario Bros. Wii      Wii           2009.0  Platform  Nintendo   Nintendo     14.44      6.94      4.70          87.0         8.4  
# 39    Super Smash Bros. Brawl      Wii           2008.0  Fighting  Nintendo  Game Arts      6.62      2.55      2.66          93.0         8.9   
# 49         Super Mario Galaxy      Wii           2007.0  Platform  Nintendo   Nintendo      6.06      3.35      1.20          97.0         8.9

#TAREFA
#Lembre-se da outra filtragem que fizemos pegando apenas as linhas que superaram $1 milhão em vendas em pelo menos uma das três regiões. Execute a mesma filtragem abaixo, mas desta vez usando query(). Atribua sua string de consulta à variável chamada q_string, depois imprima as primeiras 5 linhas do resultado de query() em df com q_string como parâmetro.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')
df['user_score'] = pd.to_numeric(df['user_score'], errors='coerce')

q_string = "na_sales >= 1 or eu_sales >= 1 or jp_sales >= 1"
print(df.query(q_string).head())

*obs: Observe que strings de consulta podem incluir as palavras-chave and/or ou os símbolos &/|, então use a opção que preferir.

#Tarefa 1
#Para completar esta tarefa, você vai precisar aplicar suas habilidades de filtragem. A variável developers contém uma lista de empresas. Filtre o DataFrame df para incluir apenas os jogos que atendam às seguintes condições:

#O jogo é vendido nas três regiões (América do Norte, Europa e Japão).
#As vendas no Japão foram maiores que as vendas combinadas na América do Norte e na Europa.
#A empresa que desenvolveu o jogo está na lista developers.
#Recomendamos criar uma string de consulta e atribuí-la a uma variável chamada q_string. Depois use essa variável para fazer a filtragem.

#É importante observar que não há nenhuma coluna que diz explicitamente onde os jogos foram vendidos, mas você pode deduzir que um jogo não foi vendido em uma região se as vendas de lá forem iguais a 0.

#Use a variável cols para selecionar apenas as colunas 'name', 'developer', 'na_sales', 'eu_sales' e 'jp_sales' do DataFrame filtrado e atribua o resultado à variável df_filtered. Imprima o DataFrame inteiro.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')
df['user_score'] = pd.to_numeric(df['user_score'], errors='coerce')

developers = ['SquareSoft', 'Enix Corporation', 'Square Enix']
cols = ['name', 'developer', 'na_sales', 'eu_sales', 'jp_sales']

q_string = "(na_sales > 0) and (eu_sales > 0) and (jp_sales > 0) and (jp_sales > (na_sales + eu_sales)) and (developer in @developers)"
df_filtered = df.query(q_string)[cols]
print(df_filtered) 
#                                                   name  ... jp_sales
# 175                                   Final Fantasy IX  ...     2.78
# 633                              Final Fantasy Tactics  ...     1.34
# 785                                       Parasite Eve  ...     1.05
# 1296                                         Xenogears  ...     0.89
# 1780                              Brave Fencer Musashi  ...     0.65
# 2362              Dissidia 012: Duodecim Final Fantasy  ...     0.46
# 2666                                    Unlimited Saga  ...     0.56
# 3029   Final Fantasy Crystal Chronicles: Ring of Fates  ...     0.42
# 3433                                    Romancing SaGa  ...     0.47
# 3757               Tactics Ogre: Let Us Cling Together  ...     0.27
# 4195  Final Fantasy Crystal Chronicles: Echoes of Time  ...     0.27
# 4523                                      Dawn of Mana  ...     0.29
# 5587                                  Final Fantasy XI  ...     0.15

# [13 rows x 5 columns]

Substituição de valores com where()
Para entender o where(), vamos compará-lo com o método replace() que você aprendeu no curso de Python básico. Digamos que queremos modificar todos os valores 'NES' na coluna 'platform' para o nome completo, 'Nintendo Entertainment System'. Podemos fazer isso usando replace():

import pandas as pd
df = pd.read_csv('/datasets/vg_sales.csv')
df['platform'] = df['platform'].str.replace('NES', 'Nintendo Entertainment System')
# imprimindo apenas as 2 primeiras colunas
print(df.iloc[:, :2].head())
#                        name                       platform
# 0                Wii Sports                            Wii
# 1         Super Mario Bros.  Nintendo Entertainment System
# 2            Mario Kart Wii                            Wii
# 3         Wii Sports Resort                            Wii
# 4  Pokemon Red/Pokemon Blue                             GB

Chamamos str.replace() na coluna de string 'platform' e todas as instâncias de 'NES' foram substituídas pelo nome não abreviado. Observe também que usamos iloc[] para imprimir nosso resultado, em vez de selecionar uma lista de nomes de colunas que queríamos imprimir, porque foi conveniente fazer isso.
Podemos alcançar o mesmo resultado com o método where():
df['platform'] = df['platform'].where(df['platform'] != 'NES', 'Nintendo Entertainment System')
print(df.iloc[:, :2].head())


Chamamos where() na coluna 'platform' e passamos dois argumentos posicionais:

Uma condição lógica: df['platform'] != 'NES'. Como sabemos, isso verifica todos os valores na coluna 'platform' e retorna True para as linhas em que 'NES' NÃO é um valor e False caso contrário. O resultado é um objeto Series de valores booleanos.
Um novo valor para substituir aqueles valores em 'platform' para os quais a condição lógica é False.
O método where() verifica a condição em cada valor na coluna. Se a condição for True, where() não faz nada; se for False, where() substitui o valor atual pelo novo.

Também podemos usar where() para modificar mais de uma coluna de cada vez. Antes de mostrarmos como isso funciona, vamos testar sua compreensão de where() no quiz abaixo.

Qual condição lógica você passaria para where() para modificar os valores de colunas apenas quando tanto 'na_sales' quanto 'eu_sales' forem zero ou menos que zero? Lembre-se de que where() substitui valores apenas quando a expressão for False.

(df['na_sales'] > 0) | (df['eu_sales'] > 0)

Um total de vendas regionais igual a 0 na América do Norte e na Europa pode significar que o jogo nunca foi lançado fora do Japão, então queremos substituir esses valores de 0 pelo valor nulo None nessas colunas apenas quando ambas as colunas contiverem zeros ('na_sales' e 'eu_sales').

Podemos usar a condição de filtragem do quiz para fazer isso usando where():
df[['na_sales', 'eu_sales']] = df[['na_sales', 'eu_sales']].where((df['na_sales'] > 0) | (df['eu_sales'] > 0), None)
print(df[['name', 'na_sales', 'eu_sales']])

name  na_sales  eu_sales
0                         Wii Sports     41.36     28.96
1                  Super Mario Bros.     29.08      3.58
2                     Mario Kart Wii     15.68     12.76
3                  Wii Sports Resort     15.61     10.93
4           Pokemon Red/Pokemon Blue     11.27      8.89
...                              ...       ...       ...
16712  Samurai Warriors: Sanada Maru       NaN       NaN
16713               LMA Manager 2007       NaN       NaN
16714        Haitaka no Psychedelica       NaN       NaN
16715               Spirits & Spells       NaN       NaN
16716            Winning Post 8 2016       NaN       NaN

[16717 rows x 3 columns]

Para modificar valores em ambas as colunas, precisamos chamar where() em df[['na_sales', 'eu_sales']]. Observe que usar where() nessa tarefa só funciona porque o valor que queremos usar como substituto (None) é o mesmo para as duas colunas.

Agora vamos dar uma olhada em como o método where() funciona quando precisamos verificar uma inclusão. Notamos que algumas distribuidoras na coluna 'publishers' aparecem raramente, por exemplo, 'Red Flagship', 'Max Five' e '989 Sports'. Embora existam várias outras, para simplificar as coisas, vamos nos concentrar nessas três. Queremos substituir essas distribuidoras pelo valor 'other' (outro). Veja como podemos fazer isso usando o método where():

rare_publishers = ['Red Flagship', 'Max Five', '989 Sports']
df['publisher'] = df['publisher'].where(~df['publisher'].isin(rare_publishers), 'other')

print(df[df['publisher'] == 'other'].iloc[:,1:5])

            platform  year_of_release         genre publisher
5038        PS           1999.0        Sports     other
13365       PS           2001.0  Role-Playing     other
16646      PSV           2016.0        Action     other

Observe que passamos ~df['publisher'].isin(rare_publishers) como uma condição. Isso porque queremos obter False nas linhas em que distribuidoras estão na lista rare_publisher, para que você possa substituí-las.

Tarefas
Tarefa 1
Alguns gêneros no conjunto de dados não estão bem representados. Queremos unir os gêneros menos representados na categoria Diversos substituindo seus valores por 'Misc'.

Primeiro, conte quantas vezes cada valor aparece na coluna 'genre' chamando o método value_counts() e imprimindo as contagens em ordem crescente. Chame value_counts() em df['genre'] com o argumento ascending= correto.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

genre_counts = df['genre'].value_counts(ascending=True)
print(genre_counts)

Resultado
Puzzle           580
Strategy         683
Fighting         849
Simulation       874
Platform         888
Racing          1249
Adventure       1303
Shooter         1323
Role-Playing    1500
Misc            1750
Sports          2348
Action          3370
Name: genre, dtype: int64

Tarefa 2
Crie uma variável chamada genres que contém uma lista das duas categorias menos representadas da tarefa anterior: 'Puzzle' (quebra-cabeças) e 'Strategy' (estratégia). Depois use where() para modificar a coluna 'genre' de df para que os valores na lista genres sejam substituídos por 'Misc'. O pré-código contém o código da tarefa anterior para imprimir os valores únicos e verificar seu resultado.

import pandas as pd

df = pd.read_csv('/datasets/vg_sales.csv')

genres = ['Puzzle', 'Strategy']
df['genre'] = df['genre'].where(~df['genre'].isin(genres), 'Misc')

print(df['genre'].value_counts(ascending=True))

Fighting         849
Simulation       874
Platform         888
Racing          1249
Adventure       1303
Shooter         1323
Role-Playing    1500
Sports          2348
Misc            3013
Action          3370
Name: genre, dtype: int64

tarefa 3
Por padrão, quantos índices existem para um objeto Series e para um objeto DataFrame?
Objetos Series e DataFrame na pandas sempre têm índices, armazenados no atributo index (legendas de eixos para objetos Series e legendas de linhas para DataFrame). DataFrames tecnicamente têm dois índices, mas apenas as legendas de linhas são referenciadas ao usar o atributo index. Toda vez que você cria um objeto Series ou DataFrame, o atributo index correspondente é criado automaticamente com valores padrão se os valores de índice não forem especificados.

Você está trabalhando com o conjunto de dados de vendas de videogame mencionado anteriormente no capítulo e quer selecionar os jogos lançados entre 2006 e 2008. Como fazer isso?
df[(df['year_of_release'] >= 2006) & (df['year_of_release'] <= 2008)]
df.query('year_of_release >= 2006 and year_of_release <= 2008')
df.query('year_of_release in [2006, 2007, 2008]')
df[df['year_of_release'].isin([2006, 2007, 2008])]

TAREFA 4
Há dois objetos DataFrame chamados clients e cities. O clients contém informações sobre os clientes, incluindo as cidades de residência deles em city_id, o citiescontém informações sobre cidades, incluindo os identificadores delas em city_ide a população em population.

Como filtrar clientes em cidades com população superior a 100.000?
large_cities = cities[cities['population'] > 100000]['city_id']
clients_in_large_cities = clients.query('city_id in @large_cities']

Construindo uma lista de valores city_id com populações superiores a 100.000 e consultando clients com city_id dessa lista.
large_cities = cities[cities['population'] > 100000]['city_id']
clients_in_large_cities = clients[clients['city_id'].isin(large_cities)]

Você deseja preencher os valores ausentes de year_released para um determinado videogame com uma constante. Qual função você pode usar?
- where() funciona como a instrução if-then. Podemos construir uma condição para verificar se year_released de um videogame é um valor ausente e, se a condição for verdadeira, substituir os valores ausentes de year_released por alguma constante.
- Podemos construir uma condição para verificar se o year_released de um videogame é um valor ausente e, se for o caso, retornar um índice lógico. Esse índice lógico pode ser usado com loc[] para substituir os valores ausentes de year_released por alguma constante.
- Podemos construir uma condição para verificar se o year_released de um videogame é um valor ausente e, se for o caso, retornar um índice lógico. Esse índice lógico pode ser usado com iloc[] para substituir os valores ausentes de year_released por alguma constante.


PROJETO
É hora de colocar todas as abordagens que você aprendeu em prática. Fazer uma pausa na aprendizagem dos materiais e aplicar suas habilidades atuais é importante para garantir que você esteja com tudo pronto para usar seu novo conhecimento.

Este capítulo apresenta um conjunto de pequenas tarefas que você precisa resolver usando um novo conjunto de dados com informação sobre passageiros do Titanic.

Resolver os pequenos problemas apresentados aqui é essencial para concluir o projeto do capítulo. É importante mencionar que você não vai seguir todas as etapas de um projeto real. Às vezes, será necessário apenas tirar alguma conclusão do que você vê sem tomar qualquer medida para resolver o problema. Isso porque seu objetivo principal neste ponto é revisar todo o material que aprendeu.

Com isso em mente, vamos começar.

Atividade 1: O conjunto de dados já foi lido para você. Chame o método info() para ter uma ideia melhor dos dados disponíveis.
import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

# escreva seu código aqui
df.info()

class 'pandas.core.frame.DataFrame'>
RangeIndex: 891 entries, 0 to 890
Data columns (total 15 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   survived     891 non-null    int64
 1   pclass       891 non-null    int64
 2   sex          891 non-null    object
 3   age          714 non-null    float64
 4   sibsp        891 non-null    int64
 5   parch        891 non-null    int64
 6   fare         891 non-null    float64
 7   embarked     889 non-null    object
 8   class        891 non-null    object
 9   who          891 non-null    object
 10  adult_male   891 non-null    bool
 11  deck         203 non-null    object
 12  embark_town  889 non-null    object
 13  alive        891 non-null    object
 14  alone        891 non-null    bool
dtypes: bool(2), float64(2), int64(4), object(7)
memory usage: 92.4+ KB

Atividade 2: Vamos conferir as colunas 'deck' e 'age', que têm o maior número de valores ausentes. Use filtragem para obter as linhas com valor ausente na coluna 'deck' ou na 'age'. Armazene o resultado na variável mis_val_rows e imprima.

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

mis_val_rows = df[df['deck'].isnull() | df['age'].isnull()]
print(mis_val_rows)

     survived  pclass     sex   age  ...  deck  embark_town  alive  alone
0           0       3    male  22.0  ...   NaN  Southampton     no  False
2           1       3  female  26.0  ...   NaN  Southampton    yes   True
4           0       3    male  35.0  ...   NaN  Southampton     no   True
5           0       3    male   NaN  ...   NaN   Queenstown     no   True
7           0       3    male   2.0  ...   NaN  Southampton     no  False
8           1       3  female  27.0  ...   NaN  Southampton    yes  False
9           1       2  female  14.0  ...   NaN    Cherbourg    yes  False
12          0       3    male  20.0  ...   NaN  Southampton     no   True
13          0       3    male  39.0  ...   NaN  Southampton     no  False
14          0       3  female  14.0  ...   NaN  Southampton     no   True
15          1       2  female  55.0  ...   NaN  Southampton    yes   True
16          0       3    male   2.0  ...   NaN   Queenstown     no  False
17          1       2    male   NaN  ...   NaN  Southampton    yes   True
18          0       3  female  31.0  ...   NaN  Southampton     no  False
19          1       3  female   NaN  ...   NaN    Cherbourg    yes   True
20          0       2    male  35.0  ...   NaN  Southampton     no   True
22          1       3  female  15.0  ...   NaN   Queenstown    yes   True
24          0       3  female   8.0  ...   NaN  Southampton     no  False
25          1       3  female  38.0  ...   NaN  Southampton    yes  False
26          0       3    male   NaN  ...   NaN    Cherbourg     no   True
28          1       3  female   NaN  ...   NaN   Queenstown    yes   True
29          0       3    male   NaN  ...   NaN  Southampton     no   True
30          0       1    male  40.0  ...   NaN    Cherbourg     no   True
31          1       1  female   NaN  ...     B    Cherbourg    yes  False
32          1       3  female   NaN  ...   NaN   Queenstown    yes   True
33          0       2    male  66.0  ...   NaN  Southampton     no   True
34          0       1    male  28.0  ...   NaN    Cherbourg     no  False
35          0       1    male  42.0  ...   NaN  Southampton     no  False
36          1       3    male   NaN  ...   NaN    Cherbourg    yes   True
37          0       3    male  21.0  ...   NaN  Southampton     no   True
..        ...     ...     ...   ...  ...   ...          ...    ...    ...
852         0       3  female   9.0  ...   NaN    Cherbourg     no  False
854         0       2  female  44.0  ...   NaN  Southampton     no  False
855         1       3  female  18.0  ...   NaN  Southampton    yes  False
856         1       1  female  45.0  ...   NaN  Southampton    yes  False
858         1       3  female  24.0  ...   NaN    Cherbourg    yes  False
859         0       3    male   NaN  ...   NaN    Cherbourg     no   True
860         0       3    male  41.0  ...   NaN  Southampton     no  False
861         0       2    male  21.0  ...   NaN  Southampton     no  False
863         0       3  female   NaN  ...   NaN  Southampton     no  False
864         0       2    male  24.0  ...   NaN  Southampton     no   True
865         1       2  female  42.0  ...   NaN  Southampton    yes   True
866         1       2  female  27.0  ...   NaN    Cherbourg    yes  False
868         0       3    male   NaN  ...   NaN  Southampton     no   True
869         1       3    male   4.0  ...   NaN  Southampton    yes  False
870         0       3    male  26.0  ...   NaN  Southampton     no   True
873         0       3    male  47.0  ...   NaN  Southampton     no   True
874         1       2  female  28.0  ...   NaN    Cherbourg    yes  False
875         1       3  female  15.0  ...   NaN    Cherbourg    yes   True
876         0       3    male  20.0  ...   NaN  Southampton     no   True
877         0       3    male  19.0  ...   NaN  Southampton     no   True
878         0       3    male   NaN  ...   NaN  Southampton     no   True
880         1       2  female  25.0  ...   NaN  Southampton    yes  False
881         0       3    male  33.0  ...   NaN  Southampton     no   True
882         0       3  female  22.0  ...   NaN  Southampton     no   True
883         0       2    male  28.0  ...   NaN  Southampton     no   True
884         0       3    male  25.0  ...   NaN  Southampton     no   True
885         0       3  female  39.0  ...   NaN   Queenstown     no  False
886         0       2    male  27.0  ...   NaN  Southampton     no   True
888         0       3  female   NaN  ...   NaN  Southampton     no  False
890         0       3    male  32.0  ...   NaN   Queenstown     no   True

[707 rows x 15 columns]

Atividade: Também seria útil examinar as linhas com um valor ausente na coluna 'age', mas não na coluna 'deck'. Há linhas assim? Filtre o DataFrame e armazene o resultado na variável age_nan. Por fim, imprima a variável para visualizar os conteúdos.

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

age_nan = df[df['age'].isnull() & df['deck'].notnull()]
print(age_nan)

    survived  pclass     sex  age  ...  deck  embark_town  alive  alone
31          1       1  female  NaN  ...     B    Cherbourg    yes  False
55          1       1    male  NaN  ...     C  Southampton    yes   True
128         1       3  female  NaN  ...     F    Cherbourg    yes  False
166         1       1  female  NaN  ...     E  Southampton    yes  False
185         0       1    male  NaN  ...     A  Southampton     no   True
284         0       1    male  NaN  ...     A  Southampton     no   True
298         1       1    male  NaN  ...     C  Southampton    yes   True
303         1       2  female  NaN  ...     E   Queenstown    yes   True
351         0       1    male  NaN  ...     C  Southampton     no   True
457         1       1  female  NaN  ...     D  Southampton    yes  False
475         0       1    male  NaN  ...     A  Southampton     no   True
527         0       1    male  NaN  ...     C  Southampton     no   True
669         1       1  female  NaN  ...     C  Southampton    yes  False
711         0       1    male  NaN  ...     C  Southampton     no   True
740         1       1    male  NaN  ...     D  Southampton    yes   True
776         0       3    male  NaN  ...     F   Queenstown     no   True
815         0       1    male  NaN  ...     B  Southampton     no   True
839         1       1    male  NaN  ...     C    Cherbourg    yes   True
849         1       1  female  NaN  ...     C    Cherbourg    yes  False

[19 rows x 15 columns]

Atividade 4: Vamos examinar a coluna 'deck' e seus valores. Primeiro, extraia a coluna 'deck' do DataFrame e armazene-a na variável deck_col.
Em seguida, use o método apropriado para contar o número de vezes que cada valor unívoco aparece naquela coluna, incluindo valores ausentes. Armazene o resultado na variável deck_val.
Por fim, ordene os resultados da contagem por índice usando o método apropriado. Isso é necessário porque a coluna 'deck' contém valores de uma letra, como A, B, C, etc. Armazene os resultados ordenados na variável deck_val.
Por fim, imprima deck_val chamando a função print().

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

deck_col = df['deck']
deck_val = deck_col.value_counts(dropna=False).sort_index()

print(deck_val)

A       15
B       47
C       59
D       33
E       32
F       13
G        4
NaN    688
Name: deck, dtype: int64

Atividade 5: Preencha os valores ausentes na coluna 'deck' com 'Unknown' (Desconhecido). Quando terminar, imprima as primeiras linhas do DataFrame.

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

df['deck'] = df['deck'].fillna('Unknown')

print(df.head())

   survived  pclass     sex   age  ...     deck  embark_town  alive  alone
0         0       3    male  22.0  ...  Unknown  Southampton     no  False
1         1       1  female  38.0  ...        C    Cherbourg    yes  False
2         1       3  female  26.0  ...  Unknown  Southampton    yes   True
3         1       1  female  35.0  ...        C  Southampton    yes  False
4         0       3    male  35.0  ...  Unknown  Southampton     no   True

[5 rows x 15 columns]

Atividade 6: Por fim, vamos obter o mesmo resultado, mas usando o método where(). Quando terminar, imprima as primeiras linhas do DataFrame.
import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')

df['deck'] = df['deck'].where(df['deck'].notnull(), 'Unknown')
print(df.head())

Atividade 7: Para verificar os resultados da substituição, filtre o DataFrame para extrair todas as linhas em que o valor da coluna 'deck' é 'Unknown'. Use um filtro simples para concluir a tarefa. Salve o DataFrame resultante na variável deck_unknown e a imprime.

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')
df['deck'] = df['deck'].fillna('Unknown')

deck_unknown = df[df['deck'] == 'Unknown']

print(deck_unknown)

     survived  pclass     sex   age  ...     deck  embark_town  alive  alone
0           0       3    male  22.0  ...  Unknown  Southampton     no  False
2           1       3  female  26.0  ...  Unknown  Southampton    yes   True
4           0       3    male  35.0  ...  Unknown  Southampton     no   True
5           0       3    male   NaN  ...  Unknown   Queenstown     no   True
7           0       3    male   2.0  ...  Unknown  Southampton     no  False
8           1       3  female  27.0  ...  Unknown  Southampton    yes  False
9           1       2  female  14.0  ...  Unknown    Cherbourg    yes  False
12          0       3    male  20.0  ...  Unknown  Southampton     no   True
13          0       3    male  39.0  ...  Unknown  Southampton     no  False
14          0       3  female  14.0  ...  Unknown  Southampton     no   True
15          1       2  female  55.0  ...  Unknown  Southampton    yes   True
16          0       3    male   2.0  ...  Unknown   Queenstown     no  False
17          1       2    male   NaN  ...  Unknown  Southampton    yes   True
18          0       3  female  31.0  ...  Unknown  Southampton     no  False
19          1       3  female   NaN  ...  Unknown    Cherbourg    yes   True
20          0       2    male  35.0  ...  Unknown  Southampton     no   True
22          1       3  female  15.0  ...  Unknown   Queenstown    yes   True
24          0       3  female   8.0  ...  Unknown  Southampton     no  False
25          1       3  female  38.0  ...  Unknown  Southampton    yes  False
26          0       3    male   NaN  ...  Unknown    Cherbourg     no   True
28          1       3  female   NaN  ...  Unknown   Queenstown    yes   True
29          0       3    male   NaN  ...  Unknown  Southampton     no   True
30          0       1    male  40.0  ...  Unknown    Cherbourg     no   True
32          1       3  female   NaN  ...  Unknown   Queenstown    yes   True
33          0       2    male  66.0  ...  Unknown  Southampton     no   True
34          0       1    male  28.0  ...  Unknown    Cherbourg     no  False
35          0       1    male  42.0  ...  Unknown  Southampton     no  False
36          1       3    male   NaN  ...  Unknown    Cherbourg    yes   True
37          0       3    male  21.0  ...  Unknown  Southampton     no   True
38          0       3  female  18.0  ...  Unknown  Southampton     no  False
..        ...     ...     ...   ...  ...      ...          ...    ...    ...
852         0       3  female   9.0  ...  Unknown    Cherbourg     no  False
854         0       2  female  44.0  ...  Unknown  Southampton     no  False
855         1       3  female  18.0  ...  Unknown  Southampton    yes  False
856         1       1  female  45.0  ...  Unknown  Southampton    yes  False
858         1       3  female  24.0  ...  Unknown    Cherbourg    yes  False
859         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
860         0       3    male  41.0  ...  Unknown  Southampton     no  False
861         0       2    male  21.0  ...  Unknown  Southampton     no  False
863         0       3  female   NaN  ...  Unknown  Southampton     no  False
864         0       2    male  24.0  ...  Unknown  Southampton     no   True
865         1       2  female  42.0  ...  Unknown  Southampton    yes   True
866         1       2  female  27.0  ...  Unknown    Cherbourg    yes  False
868         0       3    male   NaN  ...  Unknown  Southampton     no   True
869         1       3    male   4.0  ...  Unknown  Southampton    yes  False
870         0       3    male  26.0  ...  Unknown  Southampton     no   True
873         0       3    male  47.0  ...  Unknown  Southampton     no   True
874         1       2  female  28.0  ...  Unknown    Cherbourg    yes  False
875         1       3  female  15.0  ...  Unknown    Cherbourg    yes   True
876         0       3    male  20.0  ...  Unknown  Southampton     no   True
877         0       3    male  19.0  ...  Unknown  Southampton     no   True
878         0       3    male   NaN  ...  Unknown  Southampton     no   True
880         1       2  female  25.0  ...  Unknown  Southampton    yes  False
881         0       3    male  33.0  ...  Unknown  Southampton     no   True
882         0       3  female  22.0  ...  Unknown  Southampton     no   True
883         0       2    male  28.0  ...  Unknown  Southampton     no   True
884         0       3    male  25.0  ...  Unknown  Southampton     no   True
885         0       3  female  39.0  ...  Unknown   Queenstown     no  False
886         0       2    male  27.0  ...  Unknown  Southampton     no   True
888         0       3  female   NaN  ...  Unknown  Southampton     no  False
890         0       3    male  32.0  ...  Unknown   Queenstown     no   True

[688 rows x 15 columns]


Atividade 8: Agora, vamos obter o mesmo resultado, mas desta vez usando o método query(). Armazene o resultado na mesma variável deck_unknown e a imprima.
import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')
df['deck'] = df['deck'].fillna('Unknown')

deck_unknown = df.query("deck == 'Unknown'")

print( deck_unknown )

     survived  pclass     sex   age  ...     deck  embark_town  alive  alone
0           0       3    male  22.0  ...  Unknown  Southampton     no  False
2           1       3  female  26.0  ...  Unknown  Southampton    yes   True
4           0       3    male  35.0  ...  Unknown  Southampton     no   True
5           0       3    male   NaN  ...  Unknown   Queenstown     no   True
7           0       3    male   2.0  ...  Unknown  Southampton     no  False
8           1       3  female  27.0  ...  Unknown  Southampton    yes  False
9           1       2  female  14.0  ...  Unknown    Cherbourg    yes  False
12          0       3    male  20.0  ...  Unknown  Southampton     no   True
13          0       3    male  39.0  ...  Unknown  Southampton     no  False
14          0       3  female  14.0  ...  Unknown  Southampton     no   True
15          1       2  female  55.0  ...  Unknown  Southampton    yes   True
16          0       3    male   2.0  ...  Unknown   Queenstown     no  False
17          1       2    male   NaN  ...  Unknown  Southampton    yes   True
18          0       3  female  31.0  ...  Unknown  Southampton     no  False
19          1       3  female   NaN  ...  Unknown    Cherbourg    yes   True
20          0       2    male  35.0  ...  Unknown  Southampton     no   True
22          1       3  female  15.0  ...  Unknown   Queenstown    yes   True
24          0       3  female   8.0  ...  Unknown  Southampton     no  False
25          1       3  female  38.0  ...  Unknown  Southampton    yes  False
26          0       3    male   NaN  ...  Unknown    Cherbourg     no   True
28          1       3  female   NaN  ...  Unknown   Queenstown    yes   True
29          0       3    male   NaN  ...  Unknown  Southampton     no   True
30          0       1    male  40.0  ...  Unknown    Cherbourg     no   True
32          1       3  female   NaN  ...  Unknown   Queenstown    yes   True
33          0       2    male  66.0  ...  Unknown  Southampton     no   True
34          0       1    male  28.0  ...  Unknown    Cherbourg     no  False
35          0       1    male  42.0  ...  Unknown  Southampton     no  False
36          1       3    male   NaN  ...  Unknown    Cherbourg    yes   True
37          0       3    male  21.0  ...  Unknown  Southampton     no   True
38          0       3  female  18.0  ...  Unknown  Southampton     no  False
..        ...     ...     ...   ...  ...      ...          ...    ...    ...
852         0       3  female   9.0  ...  Unknown    Cherbourg     no  False
854         0       2  female  44.0  ...  Unknown  Southampton     no  False
855         1       3  female  18.0  ...  Unknown  Southampton    yes  False
856         1       1  female  45.0  ...  Unknown  Southampton    yes  False
858         1       3  female  24.0  ...  Unknown    Cherbourg    yes  False
859         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
860         0       3    male  41.0  ...  Unknown  Southampton     no  False
861         0       2    male  21.0  ...  Unknown  Southampton     no  False
863         0       3  female   NaN  ...  Unknown  Southampton     no  False
864         0       2    male  24.0  ...  Unknown  Southampton     no   True
865         1       2  female  42.0  ...  Unknown  Southampton    yes   True
866         1       2  female  27.0  ...  Unknown    Cherbourg    yes  False
868         0       3    male   NaN  ...  Unknown  Southampton     no   True
869         1       3    male   4.0  ...  Unknown  Southampton    yes  False
870         0       3    male  26.0  ...  Unknown  Southampton     no   True
873         0       3    male  47.0  ...  Unknown  Southampton     no   True
874         1       2  female  28.0  ...  Unknown    Cherbourg    yes  False
875         1       3  female  15.0  ...  Unknown    Cherbourg    yes   True
876         0       3    male  20.0  ...  Unknown  Southampton     no   True
877         0       3    male  19.0  ...  Unknown  Southampton     no   True
878         0       3    male   NaN  ...  Unknown  Southampton     no   True
880         1       2  female  25.0  ...  Unknown  Southampton    yes  False
881         0       3    male  33.0  ...  Unknown  Southampton     no   True
882         0       3  female  22.0  ...  Unknown  Southampton     no   True
883         0       2    male  28.0  ...  Unknown  Southampton     no   True
884         0       3    male  25.0  ...  Unknown  Southampton     no   True
885         0       3  female  39.0  ...  Unknown   Queenstown     no  False
886         0       2    male  27.0  ...  Unknown  Southampton     no   True
888         0       3  female   NaN  ...  Unknown  Southampton     no  False
890         0       3    male  32.0  ...  Unknown   Queenstown     no   True

[688 rows x 15 columns]

Atividade 9: Agora vamos examinar duplicados. Vamos supor que já sabemos que eles existem nos nossos dados. O objetivo é filtrar o DataFrame para extrair apenas linhas duplicadas e armazená-las na variável duplicates. Por fim, imprima a variável duplicates.

import pandas as pd

df = pd.read_csv('/datasets/titanic.csv')
df['deck'] = df['deck'].fillna('Unknown')

duplicates = df[df.duplicated()]

print( duplicates )

     survived  pclass     sex   age  ...     deck  embark_town  alive  alone
47          1       3  female   NaN  ...  Unknown   Queenstown    yes   True
76          0       3    male   NaN  ...  Unknown  Southampton     no   True
77          0       3    male   NaN  ...  Unknown  Southampton     no   True
87          0       3    male   NaN  ...  Unknown  Southampton     no   True
95          0       3    male   NaN  ...  Unknown  Southampton     no   True
101         0       3    male   NaN  ...  Unknown  Southampton     no   True
121         0       3    male   NaN  ...  Unknown  Southampton     no   True
133         1       2  female  29.0  ...  Unknown  Southampton    yes  False
173         0       3    male  21.0  ...  Unknown  Southampton     no   True
196         0       3    male   NaN  ...  Unknown   Queenstown     no   True
198         1       3  female   NaN  ...  Unknown   Queenstown    yes   True
201         0       3    male   NaN  ...  Unknown  Southampton     no  False
213         0       2    male  30.0  ...  Unknown  Southampton     no   True
223         0       3    male   NaN  ...  Unknown  Southampton     no   True
241         1       3  female   NaN  ...  Unknown   Queenstown    yes  False
260         0       3    male   NaN  ...  Unknown   Queenstown     no   True
274         1       3  female   NaN  ...  Unknown   Queenstown    yes   True
295         0       1    male   NaN  ...  Unknown    Cherbourg     no   True
300         1       3  female   NaN  ...  Unknown   Queenstown    yes   True
304         0       3    male   NaN  ...  Unknown  Southampton     no   True
313         0       3    male  28.0  ...  Unknown  Southampton     no   True
320         0       3    male  22.0  ...  Unknown  Southampton     no   True
324         0       3    male   NaN  ...  Unknown  Southampton     no  False
335         0       3    male   NaN  ...  Unknown  Southampton     no   True
343         0       2    male  25.0  ...  Unknown  Southampton     no   True
354         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
355         0       3    male  28.0  ...  Unknown  Southampton     no   True
358         1       3  female   NaN  ...  Unknown   Queenstown    yes   True
359         1       3  female   NaN  ...  Unknown   Queenstown    yes   True
364         0       3    male   NaN  ...  Unknown   Queenstown     no  False
..        ...     ...     ...   ...  ...      ...          ...    ...    ...
666         0       2    male  25.0  ...  Unknown  Southampton     no   True
674         0       2    male   NaN  ...  Unknown  Southampton     no   True
692         1       3    male   NaN  ...  Unknown  Southampton    yes   True
696         0       3    male  44.0  ...  Unknown  Southampton     no   True
709         1       3    male   NaN  ...  Unknown    Cherbourg    yes  False
732         0       2    male   NaN  ...  Unknown  Southampton     no   True
733         0       2    male  23.0  ...  Unknown  Southampton     no   True
734         0       2    male  23.0  ...  Unknown  Southampton     no   True
738         0       3    male   NaN  ...  Unknown  Southampton     no   True
739         0       3    male   NaN  ...  Unknown  Southampton     no   True
757         0       2    male  18.0  ...  Unknown  Southampton     no   True
758         0       3    male  34.0  ...  Unknown  Southampton     no   True
760         0       3    male   NaN  ...  Unknown  Southampton     no   True
773         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
790         0       3    male   NaN  ...  Unknown   Queenstown     no   True
792         0       3  female   NaN  ...  Unknown  Southampton     no  False
800         0       2    male  34.0  ...  Unknown  Southampton     no   True
808         0       2    male  39.0  ...  Unknown  Southampton     no   True
832         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
837         0       3    male   NaN  ...  Unknown  Southampton     no   True
838         1       3    male  32.0  ...  Unknown  Southampton    yes   True
844         0       3    male  17.0  ...  Unknown  Southampton     no   True
846         0       3    male   NaN  ...  Unknown  Southampton     no  False
859         0       3    male   NaN  ...  Unknown    Cherbourg     no   True
863         0       3  female   NaN  ...  Unknown  Southampton     no  False
870         0       3    male  26.0  ...  Unknown  Southampton     no   True
877         0       3    male  19.0  ...  Unknown  Southampton     no   True
878         0       3    male   NaN  ...  Unknown  Southampton     no   True
884         0       3    male  25.0  ...  Unknown  Southampton     no   True
886         0       2    male  27.0  ...  Unknown  Southampton     no   True

[107 rows x 15 columns]

Atvidade 10: Vamos continuar trabalhando com duplicados. Seu objetivo é contar o número de vezes que cada valor unívoco aparece na coluna 'who'. Armazene o resultado na variável who_unique_val e a imprima.
import pandas as pd

df = pd.read_csv('/datasets/titanic_updated.csv')

who_unique_val = df['who'].value_counts()
print(who_unique_val)

man      537
woman    271
child     69
Child     14
Name: who, dtype: int64


Atividade 11: Reparamos que a coluna 'who' contém dois valores idênticos: 'child' e 'Child'. Para garantir a consistência, vamos converter todos os valores nessa coluna para minúsculas. Substituiremos a coluna original por uma nova em que todos os valores 'Child' serão substituídos por 'child'. Depois de fazer a substituição, chame o método value_counts() na coluna 'who' para conferir os resultados.

import pandas as pd

df = pd.read_csv('/datasets/titanic_updated.csv')

df['who'] = df['who'].str.lower()
print(df['who'].value_counts())

man      537
woman    271
child     83
Name: who, dtype: int64
'''