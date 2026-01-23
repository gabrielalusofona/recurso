# Aprendizagem Automatizada II

## Trabalho Final

### Descrição
O objetivo deste trabalho consiste em desenvolver, avaliar e selecionar redes neuronais profundas para tarefas de classificação e segmentação de imagens. O conjunto de dados disponibilizado é constituído por fotografias de Pokémon capturadas nas imediações do campus da Universidade de Lisboa (UL). Abaixo, apresenta-se uma composição das primeiras 100 imagens do conjunto de dados:

<img width="740" height="190" alt="image" src="https://github.com/user-attachments/assets/0996a794-ef96-488a-9adc-bdd74fa0c27f" />

Cada imagem está representada por um array com dimensões 64x64x3, correspondendo a 64x64 píxeis com três canais de cor (RGB). Adicionalmente, estão disponíveis máscaras de segmentação que indicam a região correspondente a cada Pokémon, conforme ilustrado a seguir:

<img width="738" height="187" alt="image" src="https://github.com/user-attachments/assets/3b971d3c-b05c-48f8-99dd-84fc0f8af6b1" />

Cada máscara de segmentação é representada por um array 3D com dimensões 64x64x1. Tanto as imagens como as máscaras têm valores normalizados no intervalo de 0 a 1.

Além das imagens e das máscaras, é fornecido um ficheiro .CSV que indica, para cada imagem, o nome e os tipos principal e secundário de cada Pokémon, na mesma ordem das imagens, e um ficheiro TXT que lista os 10 diferentes tipos. A tabela CSV inclui também o índice dos tipos de cada Pokémon (de acordo com a lista do ficheiro .TXT), para maior conveniência. Todos os dados deverão ser carregados utilizando a função load_data presente no módulo utils.py.

A função load_data disponibiliza os tipos principais num array codificado em one-hot e os tipos principal e secundário num array de 10 colunas, com um valor de 1 para os tipos correspondentes a cada Pokémon e um valor de 0 para os restantes. Recomenda-se a utilização desta função e destas codificações para as tarefas especificadas abaixo.

Os dados estão divididos em 4000 imagens para treino e validação, e 500 imagens reservadas para teste. Para a validação, recomenda-se a utilização de 500 imagens retiradas do primeiro conjunto de 4000, embora esta decisão seja deixada ao critério do estudante.

Neste trabalho, deverão ser realizadas as seguintes tarefas:

a) Classificação Multiclasse $\rightarrow$ Desenvolver e treinar uma rede neuronal que seja capaz de prever o tipo principal de um Pokémon a partir de uma imagem fornecida. Utilize um otimizador Adam ou SGD com taxa de aprendizagem de $10^{-3}$. Tente obter uma taxa de precisão final acima dos 95%.

b) Classificação Multirrótulo $\rightarrow$ Desenvolver e treinar uma rede neuronal que seja capaz de prever os tipos associados a um Pokémon a partir de uma imagem fornecida. Utilize BinaryCrossentropy como função de perda, com ponderação para lidar com classes desequilibradas. Tente obter uma taxa de precisão final acima dos 95%.

c) Segmentação Semântica $\rightarrow$ Desenvolver e treinar uma rede neuronal que seja capaz de gerar uma máscara que indique os píxeis correspondentes ao Pokémon numa imagem fornecida. Utilize a *Mean Intersection over Union* e *Pixel Accuracy* como métricas de avaliação.


Adicionalmente, há uma tarefa opcional (correspondente a 10% da nota final), que consiste em utilizar redes profundas pré-treinadas no ImageNet como extratores de características para as duas tarefas de classificação. Nesta tarefa opcional, deverá descarregar e adaptar redes disponíveis no módulo pytorch e discutir o efeito de utilizar estas redes pré-treinadas nas camadas convolucionais, em comparação com o treino das suas próprias redes utilizando este conjunto de dados.


### Instruções
Neste trabalho, será avaliado tanto pela implementação dos seus modelos como pelo raciocínio, experimentação e compreensão dos temas abordados. Por conseguinte, deve prestar igual atenção às questões colocadas no ficheiro report.md. Explicações confusas, informações omissas ou declarações incorretas serão penalizadas.

Guarde os seus gráficos em ficheiros .png e inclua-os nas suas respostas. Nas respostas, pode referenciar ficheiros .png ou .html utilizando a sintaxe Markdown ou apenas referenciado-os pelo nome. Consulte as instruções no ficheiro report.md. Pode utilizar estes métodos para apresentar gráficos de treino, comparações entre as máscaras previstas e as máscaras reais, entre outros.

Para cada tarefa, deve ter em consideração vários aspetos, tais como:

1. Arquitetura da Rede $\rightarrow$ Escolha as camadas apropriadas e justifique a sua escolha. Experimente também diferentes modelos para encontrar o melhor e explique este processo.
2. Funções de custo $\rightarrow$ Escolha as funções de custo corretas e explique a sua escolha.
3. Treino e Sobreajuste $\rightarrow$ Apresente os gráficos relevantes para demonstrar que selecionou um bom modelo, taxas de aprendizagem, otimizador, etc.
4. Resultados e Testes $\rightarrow$ Avalie e discuta os resultados, utilizando corretamente o conjunto de teste.


### Grupos
Este trabalho prático é destinado a grupos de 2 estudantes. Todos os estudantes devem procurar formar parcerias para o trabalho. No entanto, os estudantes que não conseguirem encontrar um parceiro e não registarem um grupo poderão, ainda assim, submeter o trabalho individualmente.

### Ficheiros

* report.md → Este é o ficheiro de questões e respostas que deve preencher antes de submeter o seu trabalho. Para grupos cada aluno deverá preencher uma versão individual do ficheiro.
* run.py → Este é o script em Python 3.x que pode ser utilizado para executar o seu trabalho. Escreva o código necessário neste ficheiro.
* utils.py → Este é um módulo com funções auxiliares para carregar os dados e examinar os resultados. Pode importar ou copiar o código deste ficheiro, mas não altere este ficheiro.
* dataset/ → Esta é uma pasta com os dados de imagem e informações de rótulos. Não renomeie nem mova esta pasta. Estes ficheiros serão esperados nesta localização durante o teste do seu código.

### Submissão
* O prazo para submissão do trabalho é 29 de Janeiro de 2026 às 23:59.
* A submissão deve ser feita via github classroom **e** moodle.
    - Github classroom: fazer commit da versão final.
    - Moodle: submeter os ficheiros em um .zip
* Apenas a última submissão enviada antes do prazo será considerada. Assim, pode alterar a versão do trabalho submetido simplesmente adicionando novos commits e/ou reenviando via moodle.
* Note que, ao submeter o ficheiro, cada estudante afirma ter participado igualmente no trabalho e está sujeito às regras de ética do departamento.


### Entregáveis
A sua submissão deverá incluir, obrigatoriamente os arquivos:
* report.md $\rightarrow$ O ficheiro de questões com as suas respostas preenchidas.
* run.py $\rightarrow$ O script que pode ser executado para treinar os modelos selecionados.
* Quaisquer módulos adicionais .py que tenham criado para organizar o seu código, caso deseje dividi-lo em vários módulos.
* Quaisquer ficheiros externos que deseje incluir como relatórios sobre os seus resultados. Estes devem ser referenciados no ficheiro de questões e respostas report.md.

Não inclua o conjunto de dados. Tente manter o arquivo compacto (<15MB).

