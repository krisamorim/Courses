'''
Neste capitulo, você vai aprender a visualizar seus dados criando gráficos de aspecto profissional.

O que exatamente você vai aprender:

Elementos que compõem bons gráficos
Como criar gráficos usando Python
Como criar histogramas e gráficos de dispersão, de linha e de barras.
Correlação entre variáveis
Distribuição de valores para variáveis unitárias
A visualização de dados nos permite identificar rapidamente padrões e relações contidos neles e auxilia na compreensão das informações. Ela também nos ajuda a tirar conclusões, fazer novas perguntas e comunicar nossas descobertas aos outros de forma mais eficaz.


Por que visualizar dados?
Existem duas razões principais para criar visualizações como um profissional de dados:

Para facilitar a análise de grandes quantidades de dados e revelar visualmente suas propriedades; em outras palavras, visualizar para analisar. Ao visualizar os dados, você pode obter instantaneamente um entendimento melhor da situação, o que seria impossível trabalhando com números brutos.
Para comunicar os resultados da análise aos seus colegas de uma maneira compreensível e efetiva.
Dados representados visualmente costumam ser muito mais fáceis de entender do que dados brutos. Visualizações também podem criar uma resposta emocional que pode ser importante e útil quando você está tentando explicar seu trabalho.

Comunicação de resultados
Outra maneira de usar gráficos é para apresentar nosso trabalho para pessoas que não têm o nosso nível de conhecimento técnico. Partes interessadas e tomadores de decisão normalmente ficam mais envolvidos e são mais facilmente convencidos por imagens do que por um texto ou números.

Aqui está um exemplo de um gráfico de barras que efetivamente passa informações sobre a receita de uma empresa de TI:

Lembre-se também de que, como analista, você é responsável pelos gráficos que produz. Tente prever quais conclusões eles sugerem e pense se elas são razoáveis e honestas.

Escolher a visualização correta
Existem muitos tipos de gráficos. Qual deles usar depende de muitos fatores, inclusive o tipo e a dimensão dos dados (ou seja, o número de variáveis representadas nele) e outros fatores que vamos abordar ao longo deste capítulo. Cada tipo pode ser útil para os analistas e leitores à sua maneira.

Aqui estão alguns exemplos dos tipos de gráficos que você vai aprender neste capítulo:

Elementos de um bom gráfico
Bons gráficos nos ajudam a tirar conclusões a partir dos dados. Eles fornecem uma boa compreensão inicial dos dados sem exigir uma análise profunda. Entretanto, o gráfico abaixo não é útil para isso, já que não está claro o que os dados representam. Vamos conferir alguns elementos que podemos adicionar a esse gráfico que vão torná-lo melhor.

Títulos
Todo gráfico deve ter um título descritivo que informa imediatamente ao leitor por que ele foi criado.

Os títulos não devem apenas reiterar o que as legendas dos eixos já informam. Pegue o gráfico sobre o peso corporal dos ratos como exemplo. Ele tem o nome "Taxa de crescimento dos ratos (Dieta #1)", que é muito melhor do que um título como "Peso corporal dos ratos vs. idade". Já fica claro a partir das legendas dos eixos que estamos mostrando o peso corporal e a idade, então um título como esse não traria informações adicionais.

Títulos podem ainda incluir um subtítulo onde a conclusão do gráfico é explicada. Por exemplo, "Taxa de crescimento dos ratos (Dieta #1): o peso aumenta linearmente com a idade até cerca de 4 meses, depois o peso começa a estabilizar".

Eixos
Os eixos devem sempre ser legendados para evitar ambiguidade sobre a quantidade ou as categorias mostradas.

Se um eixo representa alguma medida física (por exemplo, peso, velocidade, tempo, dinheiro) então você sempre deve incluir as unidades daquela medida na legenda.  Marcas nos eixos com legendas numéricas ou categóricas também devem ser incluídas para que o leitor tenha noção da escala dos dados.

Geralmente, a melhor opção é representar a variável independente no eixo X e a variável dependente, no eixo Y.

A variável independente é a causa da variação no gráfico. O valor dela é independente das outras variáveis no gráfico.
Já a variável dependente é o efeito disso. O valor dela depende das mudanças na variável independente.

Legendas de gráfico
As legendas de gráfico são úteis quando você está usando mais do que um conjunto de dados no mesmo gráfico.

O gráfico dos ratos inclui uma legenda codificada por cores que diz ao leitor que existem dados para dois ratos diferentes. Isso nos permite traçar uma terceira variável (número de ratos) em um gráfico 2D usando cores diferentes para diferenciar os animais. A legenda do gráfico comunica o significado de cada cor (roxo para o rato 1 e verde para o rato 2).

Nem todos os gráficos necessitam de legenda. Ainda assim, ela pode ajudar a reforçar as informações.


'''