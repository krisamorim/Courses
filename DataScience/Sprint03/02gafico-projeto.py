'''
O Python tem várias bibliotecas populares para construir gráficos dos seus dados. Talvez a biblioteca mais comum seja a Matplotlib. Você provavelmente vai encontrar muitas menções a essa biblioteca na internet quando procurar soluções para problemas com gráficos em Python.

Recentemente, outras bibliotecas de gráficos mais "simples" foram criadas usando a Matplotlab como base. Em especial, Seaborn e Plotly são opções populares. A Plotly também tem uma biblioteca mais nova chamada Plotly Express, que é muito intuitiva e produz gráficos bonitos desde o início.

Mas para muitos tipos de gráficos simples não precisamos usar nenhuma biblioteca externa. A boa e velha pandas tem seus próprios métodos para fazer gráficos a partir dos DataFrames e objetos Series. Nesta lição, você vai aprender a fazer gráficos usando a pandas e a exibi-los usando a Matplotlib.

O método plot() e plt.show()
Vamos começar aprendendo sobre o método plot() da pandas e o método show() da biblioteca pyplot da Matplotlib. Aqui está um exemplo de como podemos chamar plot() para construir um gráfico na pandas e depois usar show() para exibir o gráfico em toda a sua beleza:

import pandas as pd
from matplotlib import pyplot as plt

df = pd.DataFrame({'a':[2, 3, 4, 5], 'b':[4, 9, 16, 25]})
print(df)

df.plot()
plt.show()

-------
Para desenhar esse gráfico, importamos as bibliotecas pandas e pyplot da matplotlib. Uma técnica popular é usar plt como apelido para a biblioteca pyplot.

O método plot() da pandas prepara a imagem com base nos dados, enquanto a função show() de pyplot apresenta a imagem ao usuário.

Por padrão, o método plot() cria um gráfico em que todas as colunas numéricas do DataFrame são traçadas nos mesmos eixos. Os índices ficam no eixo X, e os valores das colunas ficam no eixo Y.

Se for necessário, você também pode traçar uma única coluna:

exemplo:
import pandas as pd
from matplotlib import pyplot as plt

df = pd.DataFrame({'a':[2, 3, 4, 5], 'b':[4, 9, 16, 25]})

df['b'].plot()
plt.show()

-------

Em alguns ambientes de desenvolvimento, como no Jupyter Notebook, você não precisa usar plt.show() para exibir o gráfico. No entanto, é uma boa prática sempre incluir plt.show() para que o gráfico seja exibido em qualquer ambiente que alguém possa executar o seu código.

Outra opção útil é escrever um código que salva os gráficos como arquivos de imagem. Por exemplo, podemos salvar o gráfico acima no formato PNG usando a função savefig() da matplotlib:

exemplo:
df['b'].plot()
plt.savefig('myplot.png')
--------------------------------------------------------------------------------------------------

Personalização de gráficos com parâmetros plot()
Você deve ter percebido que os gráficos que fizemos até agora são muito simples e não cumprem as práticas recomendadas abordadas anteriormente neste capítulo. Bem, plot() tem uma tonelada de parâmetros que podemos usar para consertar isso.

Títulos
Títulos para os gráficos são passados no parâmetro title= como strings:

exemplo:
df.plot(title='A e B')
plt.show()

-----------------------------------------

Estilo de linha
Nosso gráfico não está tão ruim, mas um gráfico de linha não é ideal aqui, porque implica que temos pontos de dados ao longo de toda a linha quando, na verdade, temos apenas quatro. Para deixar isso óbvio para qualquer pessoa que olhar para o gráfico, seria melhor usar um marcador de estilo diferente para os pontos de dados.

Para mudar o marcador de estilo, use o parâmetro style=. Vamos passar a ele o argumento 'o' para fazer cada valor ser marcado como um ponto.

exemplo: 
df = pd.DataFrame({'a':[2, 3, 4, 5], 'b':[4, 9, 16, 25]})

df.plot(title='A e B', style='o')
plt.show()

Existem outros marcadores de estilo também, por exemplo, style='x' marca cada ponto com um x.
Diferentes estilos podem até ser combinados. Por exemplo, quando queremos exibir tanto linhas quanto pontos, podemos usar style='o-':

exemplo:
df.plot(title='A e B', style='o-')
plt.show()

vejam mais amrcadores em https://matplotlib.org/stable/api/markers_api.html

--------------------------------
Eixos
Em todos os gráficos que você viu até agora, o eixo horizontal tinha os valores dos índices do DataFrame. Mas e se você quiser desenhar duas colunas, uma em relação a outra? Podemos usar os parâmetros x= e y= para conseguir isso:

exemplo: 
df.plot(x='b', y='a', title='A vs B', style='o')
plt.show()

-----------------
Para mudar a legenda dos eixos, podemos usar os parâmetros xlabel= e ylabel= do método plot():
exemplo:
df.plot(x='b',
        y='a',
        title='A vs B',
        style='o',
        xlabel="Oi, sou B",
        ylabel="Oi, sou A")

plt.show()

É importante mencionar que há um jeito alternativo de configurar legendas: tanto para o eixo X quanto para o Y. Em vez de especificar xlabel= e ylabel= no método plot(), podemos definir legendas com plt.xlabel() e plt.ylabel(). Aqui está como:
exemplo:
df.plot(x='b',
        y='a',
        title='A vs B',
        style='o',
        legend=False)

plt.xlabel("Olá, eu sou B") # configurando a legenda de x
plt.ylabel("Olá, eu sou A") # configurando a legenda de y
plt.show()

------------------
Depois, podemos também definir os limites dos eixos usando os parâmetros xlim= e ylim=. Eles recebem um número ou uma lista de dois números como argumento. Se você passar um único número, ele será o valor mínimo exibido para o respectivo eixo. Se você passar uma lista de dois números, o primeiro será o valor mínimo e o segundo será o valor máximo.

Vamos expandir o intervalo do eixo horizontal de 0 a 30 e definir apenas o valor mínimo do eixo vertical como 0:

exemplo:
df.plot(x='b', y='a', title='A vs B', style='o', xlim=[0, 30], ylim=0)
plt.show()

------------------
Outras opções de personalização
Outras funcionalidades podem ser adicionadas aos gráficos se você achar que eles ficariam mais fáceis de ler. Vamos adicionar linhas de grade para ajudar a observar quais valores estamos desenhando. Para fazer isso, defina o parâmetro grid= com True. Por padrão, esse parâmetro é definido como False:
exemplo:
df.plot(x='b', y='a', title='A vs B', style='o', grid=True)
plt.show()
-----------------

Tamanho da figura
Também podemos gerenciar o tamanho do gráfico com o parâmetro figsize= (tamanho da imagem). A largura e o comprimento em polegadas são passados como uma lista: figsize=[largura, altura]. Vamos comparar dois gráficos de tamanhos diferentes:

Exemplo:
# construindo um gráfico pequeno
df.plot(x='b', y='a', style='o', xlim=[0, 30], figsize=[2, 2])

# construindo um gráfico grande
df.plot(x='b', y='a', style='o', xlim=[0, 30], figsize=[10, 4])

plt.show()
-------------------
Recapitulação
Confira um resumo de todos os métodos e funções que discutimos nesta lição:

plot(): é o método da pandas que prepara uma imagem a partir dos dados.
show(): é a função da biblioteca pyplot da Matplotlib que apresenta uma imagem ao usuário.
savefig(): é a função da Matplotlib que salva o gráfico como um arquivo de imagem.
title=: é o parâmetro para definir o título do gráfico.
style=: é o parâmetro para alterar o estilo do marcador do gráfico.
x= e y=: são os parâmetros para construir duas colunas relacionadas entre si.
xlabel= e ylabel=: são os parâmetros para definir as legendas dos eixos.
xlim= e ylim=: são os parâmetros para definir os limites dos eixos.
grid=: é o parâmetro para adicionar linhas de grade.
figsize=: é o parâmetro para definir o tamanho do gráfico.
legend=: é o parâmetro para adicionar ou remover a legenda do gráfico.

------------------------
Tarefa
No pré-código fornecido, importamos as bibliotecas pandas e pyplot da Matplotlib e criamos um DataFrame chamado df.

Sua tarefa é criar um gráfico de estrelas rosas usando os dados em df. Todos os atributos necessários estão listados abaixo para sua conveniência. Siga as instruções para alcançar o resultado desejado. Se for necessário, consulte a seção de recapitulação para se lembrar dos nomes dos parâmetros.

Usando o método plot() da pandas, crie um gráfico da coluna 'a' em relação à coluna 'c' de df com os seguintes argumentos:

Título "A vs C" (maiúsculas e minúsculas são importantes, você pode copiar e colar o texto)
Marcador em forma de estrela (você pode usar um asterisco '*' para isso)
Marcadores сoloridos rosa choque (use o novo parâmetro autoexplicativo color= para isso, com o argumento 'hotpink')
Tamanho do gráfico de 5 por 5 polegadas
Intervalo do eixo X de 0 a 12
Intervalo do eixo Y de 1 a 6
O eixo X legendado com "C”
O eixo Y legendado com "A”

Código:
import pandas as pd
from matplotlib import pyplot as plt

df = pd.DataFrame({'a':[2, 3, 4, 5], 'b':[4, 9, 16, 25], 'c':[1, 3, 6, 10]})

df.plot(x='c',
        y='a',
        title='A vs C',
        style='*',
        color='hotpink',
        figsize=[5, 5],
        xlim=[0, 12],
        ylim=[1, 6],
        xlabel="C",
        ylabel="A")

plt.show()
-----------------------------------------------------------------

Um gráfico de dispersão é quando um único ponto é desenhado para cada conjunto de variáveis, mas os pontos não são conectados por linhas.
Uma parte importante da Análise Exploratória de Dados é desenvolver uma compreensão das relações entre variáveis (ou seja, colunas) nos dados.
Por exemplo, talvez seja necessário entender melhor a relação entre altura e peso, temperatura e vendas de sorvetes, nível de formação e salário ou horas dedicadas ao estudo e notas nas provas. Gráficos de dispersão são uma ótima maneira de visualizar isso.
Um gráfico de dispersão é quando um único ponto é desenhado para cada conjunto de variáveis, mas os pontos não são conectados por linhas.

Para ilustrar a utilidade dos gráficos de dispersão ainda melhor, vamos examinar um conjunto de dados de altura e peso registrado de 10.000 adultos nos EUA. Vamos começar, como sempre, lendo os dados, imprimindo as primeiras linhas e conferindo as informações gerais sobre o conjunto de dados:

import pandas as pd

df = pd.read_csv('/datasets/height_weight.csv')

print(df.head())
print()
df.info()

output:
      height      weight  age  male
0  67.345391  151.163975   26     0
1  69.131220  203.525148   44     1
2  67.710271  205.752354   42     1
3  62.412362  117.148813   27     0
4  72.967492  229.394555   49     1

<class 'pandas.core.frame.DataFrame'>
RangeIndex: 10000 entries, 0 to 9999
Data columns (total 4 columns):
 #   Column  Non-Null Count  Dtype  
---  ------  --------------  -----  
 0   height  10000 non-null  float64
 1   weight  10000 non-null  float64
 2   age     10000 non-null  int64  
 3   male    10000 non-null  int64  
dtypes: float64(2), int64(2)
memory usage: 312.6 KB

interpretação:
Os dados têm quatro colunas e 10.000 linhas, sem nenhum valor ausente. Cada linha contém dados coletados de um único indivíduo. As colunas são:

'height': altura da pessoa em polegadas
'weight': peso da pessoa em libras
'age': idade da pessoa em anos
'male': sexo da pessoa, em que 1 = masculino e 0 = feminino

Agora vamos conferir a descrição numérica dos dados:
print(df.describe())

             height        weight           age          male
count  10000.000000  10000.000000  10000.000000  10000.000000
mean      66.367560    164.157357     37.507000      0.500000
std        4.284200     33.881810      7.495236      0.500025
min       53.663133     63.700127     25.000000      0.000000
25%       63.029487    137.599803     31.000000      0.000000
50%       66.276290    163.565827     37.000000      0.500000
75%       69.676237    191.227505     44.000000      1.000000
max       79.598742    280.989699     50.000000      1.000000


A partir do resultado de describe(), podemos determinar que o intervalo de idade dos adultos no conjunto é de 25 a 50 anos. A coluna 'male' foi incluída no resultado porque é um tipo de dados numérico do Python, mas tenha em mente que essa é uma variável categórica, então não devemos dar muita atenção a essa informação.

Agora que temos algumas estatísticas resumidas, vamos usar a visualização para ter uma noção melhor dos dados. Vamos investigar a relação entre altura e peso primeiro.

Vamos começar usando o comportamento padrão do método plot() para criar um gráfico de linha, colocando altura e peso nos eixos X e Y, respectivamente:

código:
import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('/datasets/height_weight.csv')

df.plot(x='height', y='weight')
plt.show()

Opa, que bagunça! Por que nosso gráfico está assim?

Por padrão, o método plot() cria um gráfico de linha passando por todas as linhas do DataFrame em ordem. Para cada linha de dados, ele cria um ponto e o conecta ao ponto anterior usando uma linha.

Já que nosso DataFrame não é ordenado por nenhuma coluna em particular, os pontos estão por toda a parte e as linhas os conectando não têm significado, resultando nessa bagunça.

Vamos ordenar os dados por altura e tentar de novo para ver se conseguimos melhorar o gráfico:
df.sort_values('height').plot(x='height', y='weight')
plt.show()


Já está melhor, mas conectar os pontos de dados por linhas não faz sentido, já que a altura e o peso de uma pessoa não estão relacionados à altura e ao peso de outra. Cada ponto de dados representa uma medida discreta independente.

Ao decidir qual tipo de gráfico usar para os dados, é importante considerar o que cada ponto dos dados representa e como se relaciona ao próximo. Essa deve ser a primeira coisa a ser considerada ao escolher um gráfico para uma apresentação.

Nesse caso, é melhor usar pontos individuais para desenhar dados discretos como esses. É aqui onde os gráficos de dispersão entram em cena. Com um gráfico de dispersão, os dados não precisam ser ordenados, o gráfico terá sempre a mesma aparência, independentemente das linhas estarem ordenadas no DataFrame ou não. Isso também responde à pergunta sobre a relação entre os pontos de dados, já que não há nenhuma relação visível no gráfico de dispersão.

Na lição anterior, aprendemos uma forma indireta de criar gráficos de dispersão incluindo determinados argumentos no parâmetro  style=.

Por exemplo, podemos usar 'o' para fazer um gráfico de dispersão onde cada ponto é marcado com um círculo:
df.plot(x='height', y='weight', style='o')
plt.show()

Agora cada ponto de dados foi desenhado independentemente, deixando claro que há uma relação entre altura e peso. O gráfico de dispersão também permite identificar facilmente pontos atípicos. Entretanto, há uma maneira ainda melhor de criar gráficos de dispersão usando a pandas.

Podemos criar um gráfico de dispersão diretamente usando o parâmetro kind= em plot().

Esse parâmetro diz ao plot() qual tipo de gráfico ele deve criar. Neste caso, usamos o argumento 'scatter' para criar um gráfico de dispersão:
df.plot(x='height', y='weight', kind='scatter')
plt.show()

Os pontos de dados são quase idênticos em ambos os gráficos. Os pontos no segundo gráfico são um pouco menores do que os no primeiro, mas você reparou algumas outras diferenças entre as duas maneiras de criar um gráfico de dispersão?

Se não especificarmos kind='scatter', o eixo Y não é legendado por padrão e ainda ficamos com uma legenda de gráfico desnecessária. Ao criar um gráfico de dispersão explicitamente, ele já sai bem formatado com os eixos legendados.

Existe só mais uma coisa para resolver no nosso gráfico de dispersão. Com tantos pontos, muitos deles ficam sobrepostos, o que dificulta ter uma boa noção da densidade dos pontos no gráfico acima.

Entretanto, podemos lidar com esse problema usando o parâmetro alpha=. Esse parâmetro regula a transparência dos pontos e pode aceitar qualquer valor entre 0 (completamente transparente) e 1 (nada transparente). Por padrão, ele recebe o valor 1, indicando que não há transparência.

Use o botão deslizante interativo abaixo para ver como mudanças no parâmetro alpha afetam a aparência do gráfico de dispersão:

Conforme o valor de alpha diminui, os pontos ficam mais fracos, e assim é mais fácil ver onde está a maior densidade de pontos. A desvantagem é que fica mais difícil ver os pontos nas extremidades da distribuição. O melhor valor alpha a ser usado é uma questão de gosto e do que você quer enfatizar ao desenhar o gráfico.

Recapitulação
Vamos recapitular o que aprendemos até agora:

sort_values(): ordena os dados pela coluna passada.
style='o': cria um gráfico de dispersão marcando explicitamente cada ponto de dados com um círculo.
kind='scatter': cria um gráfico de dispersão usando o método padrão plot.
alpha=: define a transparência dos pontos no gráfico no valor especificado.
Agora que você entende os motivos para a criação de gráficos de dispersão e os métodos usados para isso, é hora de praticar.

Para tornar a análise mais interessante e fácil de entender, usaremos o mesmo conjunto de dados de antes, mas, desta vez, vamos analisar a relação entre height e age, em vez de weight. Construa um gráfico de dispersão para mostrar a relação entre essas duas variáveis.

Os dados da altura e peso dos adultos foram lidos na variável df no pré-código. Use o argumento kind='scatter' para criar o gráfico de dispersão desejado. Dê ao gráfico os seguintes argumentos:

O título "Adult heights" (que significa "Altura de adultos", maiúsculas e minúsculas importam)
O valor 0.36 para o alpha
O tamanho 8 x 6 polegadas
O eixo X legendado como: "Age / years" (Idade / anos)
O eixo Y legendado como: "Height / inches" (Altura / polegadas)

import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('/datasets/height_weight.csv')

df.plot(title='Adult heights', x='age', y='height', kind='scatter', alpha=0.36, figsize=[8, 6], xlabel='Age / years', ylabel='Height / inches')
plt.show()

------------------------------------------------------------------------------------
Correlação
Muitas vezes, o objetivo da análise de dados é mostrar a relação entre dois valores. Por exemplo, digamos que queremos determinar como o preço de um apartamento está relacionado ao tamanho dele. A distância do centro afeta o valor? Qual impacto tem o ano de construção ou o nível de ruído no bairro? Gráficos de dispersão nos ajudam a responder a essas perguntas nos fornecendo uma representação visual dessas relações.

A tendência da alteração de uma variável em relação à alteração de outra variável é chamada de correlação.

O gráfico de dispersão que fizemos na última lição mostra que altura e peso são positivamente correlacionáveis. Isso faz sentido porque o aumento em uma variável geralmente significa um aumento na outra. Um exemplo de uma correlação negativa seria altura da pessoa e tom de voz; normalmente, quanto mais alta a pessoa é, mais baixa é a frequência da sua voz.

Cálculo do coeficiente de correlação
Uma coisa é olhar para um gráfico de dispersão, outra é ter uma forma numérica de descrever a correlação.

Para quantificar como uma variável tende a mudar quando a outra variável muda, usamos o coeficiente de correlação de Pearson (que também é frequentemente chamado de coeficiente de correlação). Esse coeficiente aceita qualquer valor entre -1 e 1.

Um valor de -1 representa uma perfeita correlação negativa, enquanto 1 representa uma perfeita correlação positiva. Em geral, o coeficiente de correlação funciona assim:

Se um valor aumenta e o outro também aumenta, o coeficiente de correlação é positivo.
Se um permanece o mesmo enquanto o outro muda, o coeficiente é 0.
Se um diminui enquanto o outro aumenta, o coeficiente é negativo.
Quanto mais perto o coeficiente estiver de -1 ou 1, mais forte será a correlação. Por outro lado, um valor 0 significa que não existe correlação ou que existe uma conexão complexa não linear que o coeficiente não consegue mostrar.

Para te ajudar a entender a relação entre o coeficiente de correlação e a distribuição de pontos em um gráfico de dispersão, incluímos um gráfico interativo. Alterne o coeficiente de correlação para observar como a propagação dos pontos de dados muda.

Perceba que existem muitos gráficos de dispersão diferentes que podem resultar no mesmo coeficiente de correlação; isso é apenas um exemplo.

Calculando o coeficiente de correlação
Na pandas, você pode calcular o coeficiente de correlação de Pearson usando o método corr(). Para fazer isso, aplique-o à coluna que contém a primeira variável e passe a coluna com a segunda variável como um parâmetro. A ordem das variáveis não importa. Por exemplo:

Exemplo:
import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('/datasets/height_weight.csv')

Resultado:
0.9165261045538688

'''
