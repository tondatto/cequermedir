**Especificação de Requisitos de Software**

# 1. INTRODUÇÃO

Este documento especifica os requisitos de um sistema para o Cálculo de Quantitativo de Medições de obras de engenharia para a Secretaria de Estado de Infraestrutura e Logística de Mato Grosso (SINFRA-MT).

Os contratos de execução de obras rodoviárias são submetidos mensalmente ao processo de medição de serviços executados.

O processo de medição da SINFRA-MT dos contratos de obras está atualmente normatizado pela Instrução Normativa 005/2023/SINFRA/MT[^1] e pode ser resumido no seguinte fluxo:

1. A empresa executora apresenta ao fiscal da obra ou à supervisora a documentação exigida para o pagamento dos serviços executados no período;  
   1. Cronograma físico-financeiro de evolução mensal;  
   2. Diagrama linear dos serviços;  
   3. Memória de cálculo geral de medição (folha de medição, ficha de medição de canteiro e ficha para medição de mobilização de equipamentos);  
   4. Ficha dos Índices Pluviométricos;  
   5. Croqui de Localização;  
   6. Registro fotográfico/ coordenadas de acompanhamento dos serviços executados no período;  
   7. Diário de Obras;  
   8. Ensaios Tecnológicos da Empreiteira.  
2. Caso o contrato seja acompanhado por contrato de supervisão técnica, a supervisora deve analisar, aprovar, incluir o relatório de supervisão e encaminhar ao Fiscal de Obra;  
3. O fiscal de obra é responsável pela aprovação dos documentos apresentados e a devida instrução processual da medição junto à SINFRA.  
4. A Secretaria Adjunta deve aprovar tecnicamente a medição aprovada pelo fiscal de obra. Somente então, o processo estará apto a prosseguir para pagamento.  
   1. Constatando qualquer desconformidade, a medição é remetida ao fiscal da obra, que deverá sanar ou justificar em até 3 dias úteis.  
5. Após aprovação do setor, deve ser emitido o Checklist de Engenharia.

Desta forma, destacamos as atividades relacionadas ao processo de medição e a matriz de responsabilidade dos atores envolvidos:

**Matriz de Responsabilidade do processo de medição de obras**

|  Atividade | Atores do processo de medição |  |  |  |
| ----- | :---: | :---: | :---: | :---: |
|  | **Exec.** | **Super.** | **Fisc.** | **Gestor** |
| Configurar obra para medição |  | X | X |  |
| Iniciar uma nova medição | X | X | X |  |
| Informar os quantitativos de medição | X | X | X |  |
| Aprovar medição |  | X | X | X |
| Corrigir medição | X | X | X |  |

Legenda: Exec. – empresa executora do contrato; Super. – empresa supervisora da obra (quando houver); Fisc. – Fiscal da obra; Gestor – Gestor responsável pela aprovação da medição (Secretário Adjunto).

Considerando os atores envolvidos e suas responsabilidades, identificamos os casos de uso de um sistema de cálculo, registro e revisão de medições:

1. Configurações iniciais para medição  
2. Iniciar nova medição  
3. Consultar medição  
4. Lançar quantitativos  
5. Verificar crítica  
6. Consultar histórico da situação  
7. Assinar medição  
8. Revisar medição  
9. Corrigir medição rejeitada
 

# 2. CASOS DE USO

Os casos de uso neste documento descrevem de forma sucinta os requisitos gerais necessários para a execução do mesmo, bem como especifica algumas regras de negócio.

## 2.1. Configurações iniciais para medição

Para que seja possível realizar a medição da obra conforme projeto é necessário que algumas parametrizações possam ser realizadas.

### 2.1.1. Configurar parâmetros gerais da obra

Alguns parâmetros gerais necessitam ser especificados para uso nas funcionalidades do sistema.

1. Segmentação da obra \- no caso de obras rodoviárias, ou que possuam serviços relacionados, deve permitir a segmentação do trecho em estacas de 20 metros ou quilômetros, no caso de obras rodoviárias.  
2. Fluxo de aprovação das medições e identificação dos usuários.  
3. Medição com base em quantitativos predefinidos (preço unitário) ou por etapas do cronograma e avanço da obra (RDCi);

### 2.1.2. Configurar local e segmentação da obra

A obra rodoviária necessita de que sejam especificados os locais e segmentos da obra.

Os locais indicam intervalos de estacas que podem representar divisões da obra, tais como trechos, acessos, rotatórias etc. 

Também é necessário permitir que se visualize o croqui de ocorrências da obra. O croqui é uma imagem que contém um mapa simplificado da obra. O mapa representa a obra em forma linear, segmentando-a em estacas e quilômetros, e a localização dos pontos de interesse com a direção e distâncias relativas, tais como: canteiro de obras, jazidas, municípios, rios etc.

### 2.1.3. Associar itens de serviço a serviços da obra

Os serviços da obra, que serão medidos, devem ser associados a itens de serviço pré-estabelecidos no sistema, de forma que a medição calcule os quantitativos de forma correta e totalize nos serviços correspondentes.

A tela de associação deve apresentar os serviços conforme agrupamento, de forma que um serviço homônimo entre dois ou mais grupos seja facilmente identificado.

### 2.1.4. Associar serviços correlacionados

Existem serviços cuja medição acontece sempre em conjunto com um ou mais serviços específicos. 

Por exemplo, o serviço de Administração Local é definido pelo avanço físico da obra, ou seja, pelo percentual de execução de todos os demais serviços.

Outro exemplo, o transporte e fornecimento de material betuminoso são dois serviços cujo quantitativo medido é definido pelo serviço de aplicação de imprimação, ou revestimento asfáltico.

A associação desses serviços deve permitir configurar um ou mais fatores que irão multiplicar ou dividir a quantidade de referência. 

Também deve permitir configurar um ou mais critérios de medição, quando o serviço de referência for maior ou menor que certo valor.

O sistema deve permitir o relacionamento de serviços que, quando executados em sequência, ao final chegam a um produto. Por exemplo, para instalação de um bueiro em um local de rodovia, diversos serviços estão correlacionados: escavação, reaterro e compactação, colchão drenante, corpo, boca etc; todos devem estar atrelados à mesma estaca da obra.

### 2.1.5. Configurar grupos de estaca

O serviço de terraplenagem envolve atividades de destocamento, corte, transporte e aterro etc.

É necessário definir o **grupo de estacas**, indicando para lançamento dos volumes de escavação ou aterro, previstos em projeto.

Além disso, a classificação do material é necessária para a correta vinculação do serviço a ser medido.

### 2.1.6. Configurar medição de referência

O projeto executivo da obra contém a indicação de todo serviço que será executado na obra, detalhando “O que”, “Onde”, “Como”, “Quanto” e “Quando”.

No caso de contrato a preço unitário, a medição dos quantitativos de serviço deve seguir o estabelecido no projeto, não permitindo medição a maior. Havendo necessidade de ajuste do projeto, é necessário realizar um aditivo, permitindo então, modificar os quantitativos e os parâmetros do croqui da obra. Desta forma, deve ser possível realizar uma medição de referência, em que todos os quantitativos dos serviços previstos em projeto são cadastrados.

O sistema deve permitir estabelecer que alguns serviços aceitem quantidades numa faixa de valores, estabelecendo um mínimo e um máximo permitido. Por exemplo, no caso de densidade de material betuminoso.

### 2.1.7. Alterar configurações e quantidades mantendo um versionamento

Durante a execução da obra, pode-se identificar a necessidade de alteração de locais de execução de alguns serviços ou obtenção de materiais, desde que seja mais vantajoso para a administração pública. 

Como tais mudanças alteram o cálculo dos serviços e podem ocorrer em meio à execução da obra, após algumas medições, é necessário que as medições estejam relacionadas a uma versão específica da planilha de projeto, válida no momento da medição.

O versionamento das configurações e quantitativos deve manter um registro de auditoria de quem e quando foi alterado. Deve ser transparente para todos os usuários.

## 2.2. Iniciar nova medição

O usuário que iniciar a medição deve ter acesso apenas aos contratos que lhe competem.

Ao iniciar uma nova medição, deve-se indicar o período a que se refere. O período pode ser em qualquer tempo: passado, presente ou futuro. Contudo, deve restringir a sobreposição de dias entre as medições, ou seja, não deve permitir que um mesmo dia conste em mais de uma medição.

## 2.3. Lançar medição de serviços de obras rodoviárias

O lançamento de medição deve permitir que se inicie tanto a partir da lista de serviços da obra, quanto da inclusão de um item de serviço.

Conforme definido em normativa, todo serviço medido deve possuir um registro fotográfico relacionado. Portanto, os serviços que vierem a ser medidos, o sistema deve requisitar que uma ou mais imagens com informações georreferenciadas sejam anexadas ou relacionadas a partir do aplicativo “Diário de Obras”.

As medições por preço global devem permitir que se indique os trechos de quilômetros ou estacas cujos serviços estão concluídos.

Com relação a medição por preço unitário, o lançamento dos quantitativos devem seguir os estabelecidos na medição de referência/projeto. Contudo, é permitido que a obra utilize material de uma jazida mais próxima desde que garanta a qualidade esperada. Desta forma, o sistema deve permitir o ajuste dos quantitativos definidos na planilha de referência, mantendo como uma nova versão esta modificação e passando a referenciar essa nova versão para as novas medições.

A seguir, serão detalhadas especificações de serviços comuns a contratos de obras rodoviárias na modalidade preço unitário.

Importante indicar que os serviços existentes nos diversos contratos da SINFRA-MT não se limitam aos aqui identificados.

### 2.3.1. Medir Serviços Preliminares

Especificação de requisitos de serviços preliminares.

#### 2.3.1.1. Instalação de canteiros

A quantidade do serviço é medida pela proporção da área total de unidades de instalação concluídas.

A SINFRA está elaborando uma normativa específica para tratar das medições relacionadas a canteiros de obras, prevendo o aluguel de containers e outras especificidades.

#### 2.3.1.2. Fornecimento de materiais

A medição é realizada por unidades fornecidas.

#### 2.3.1.3. Medir Mobilização e Desmobilização

A medição da mobilização e desmobilização de pessoal é feita considerando a proporção mobilização.

![image1](assets/image1.png)

A mobilização de equipamentos considera a proporção de máquinas mobilizadas.

![image2](assets/image2.png)

![image3](assets/image3.png)

![image4](assets/image4.png)

### 2.3.2. Medir Terraplenagem

#### 2.3.2.1. Medir Desmatamento, Destocamento e Limpeza

Pré-condições: Estacas, largura média das estacas, densidade da vegetação

A quantidade de desmatamento, destocamento e limpeza com árvores de diâmetro de até 15cm é calculada pela Área total de um intervalo de estacas, multiplicada pelo número de lados, aplicado um fator relacionado à densidade de vegetação.

A medição é realizada de forma acumulada, em que o quantitativo final é obtido do resto da subtração entre medição atual e medição anterior.

#### 2.3.2.2. Medir Destocamento

Pré-condições: Estacas, largura média das estacas, densidade da vegetação

A quantidade de destocamento de árvores dado pela quantidade de árvores destocadas. O cálculo se dá de acordo com o porte: as de diâmetro de 15cm a 30cm; e árvores acima de 30cm. Dada a área total de um intervalo de estacas considerando a largura média, multiplica-se pelo número de lados (pistas), e aplica-se um fator pré-determinado de quantidade de árvores de acordo com a densidade de vegetação.

A medição é realizada de forma acumulada, em que o quantitativo final é obtido do resto da subtração entre medição atual e medição anterior.

#### 2.3.2.3. Escavação, carga e transporte de material

A quantidade medida corresponde ao volume de material de 1ª, 2ª ou 3ª categoria escavado de um grupo de estacas, transportado para outro grupo de estacas.

O volume é agrupado por faixa de distância média de transporte (DMT), por exemplo: até 50 metros; de 50 a 200 metros etc. A DMT é calculada pela distância entre o centro do grupo de estaca de origem ao centro do grupo de estaca de destino.

Transporte de material de terraplenagem com caminhão basculante.

A quantidade equivale ao volume escavado, aplicado um fator de densidade do solo, sem considerar o empolamento (por exemplo 1,875), multiplicado pela distância média de transporte (DMT) excedente a 3km.

#### 2.3.2.4. Compactação de aterros

A quantidade equivale ao volume escavado totalizado por grupo de DMT, multiplicado por um fator (por exemplo 0,8) para obter o volume compactado. Ao resultado, aplica-se a proporção se proctor normal ou proctor intermediário. Essa proporção varia conforme a faixa de DMT e é definida previamente.

$Q = Ved \div 1,25 \times Pn$

- Ved: Volume escavado de uma determinada faixa de DMT
- Pn: Proporção de Proctor, ou Normal ou Intermediário

### 2.3.3. Medir Pavimentação

Dentre os serviços previstos no grupo Pavimentação, identificamos:

1. Desmatamento, Destocamento e Limpeza;  
2. Expurgo de jazida;  
3. Remoção de revestimento asfáltico;  
4. Regularização do subleito, estabilização da sub-base e base;  
5. Imprimação;  
6. Tratamento superficial;  
7. Varredura da superfície;  
8. Transporte com caminhão, de acordo com a situação da rodovia;

#### 2.3.3.1. Desmatamento, Destocamento e Limpeza

Serviço medido idem ao item especificado em Terraplenagem.

#### 2.3.3.2. Expurgo de jazida

O expurgo de jazida é medido em metros cúbicos, dado pelo volume de material retirado da área de jazida.

#### 2.3.3.3. Remoção de pavimento

O serviço de **remoção de pavimento** pode ser bastante diferenciado, dependendo do tipo de pavimento.

Conforme especificado pela norma DNIT 085/2006-ES, a medição do serviço de demolição e remoção de pavimento asfáltico é dado pelo volume removido, em metros cúbicos, calculado pela extensão do trecho e a largura média, multiplicado pela espessura removida. 

Da mesma forma, aplica-se à demolição e remoção de pavimento de concreto.

Com relação ao **transporte** do material deve-se calcular o momento de transporte dado pelo peso (toneladas) multiplicado pela distância média (DMT) percorrido em terreno pavimento e não-pavimentado de média das estacadas até o destino. O peso é resultado do produto do volume removido (m³) pelo fator de densidade (toneladas por metro cúbico).

É possível que o destino seja diferente do estabelecido em projeto, desde que incorra em menor custo para a obra, por exemplo, doar parte do pavimento removido para um acesso ou prefeitura.

#### 2.3.3.4. Regularização do subleito, estabilização da sub-base e base

O serviço de regularização do **subleito** é especificado pela norma DNIT 137/2010-ES. A norma define como uma operação destinada a conformar o leito estradal, transversal e longitudinalmente, obedecendo às larguras e cotas constantes das notas de serviço de regularização de terraplenagem do projeto, compreendendo cortes ou aterros até 20 cm de espessura.

A medição é em metros quadrados, considerando a área efetivamente executada, dada pelo produto da multiplicação da extensão pela largura média. A extensão é calculada a partir da distância entre as estacas, incluindo o fracionamento.

A norma DNIT 139/2010-ES define **sub-base** como a camada de pavimentação, complementar à base e com as mesmas funções desta, executada sobre o subleito ou reforço do subleito, devidamente compactado e regularizado. 

A sub-base deve ser medida em metros cúbicos, considerando a extensão executada, largura e espessura médias.

Da mesma forma, a **base** é normatizada pela DNIT 141/2022-ES. A norma define base como camada de um pavimento, sobre a qual será construído o revestimento, destinada a resistir aos esforços verticais oriundos dos veículos, distribuindo-os adequadamente às camadas subjacentes, executada sobre a sub-base, subleito ou reforço do subleito devidamente regularizado e compactado. A medição da base deve ser em metros cúbicos, considerando o volume de material compactado na pista.

Para todos os serviços, não devem ser considerados quantitativos de serviço superiores aos indicados no projeto.

Com relação ao **transporte** dos materiais, o quantitativo de serviço é dado pelo peso transportado multiplicado pela distância percorrida (toneladas vezes metros cúbicos). O peso transportado é dado diretamente do volume (metros cúbicos) de material para regularização do subleito, sub-base, base por grupo de estaca, multiplicado pelo fator de densidade (toneladas por metro cúbico). A distância percorrida é calculada pela origem do material até o ponto médio das estacas, agrupando a distância percorrida em trecho pavimentado e não-pavimentado. 

#### 2.3.3.5. Imprimação

O serviço de imprimação consiste na aplicação de material asfáltico sobre a superfície da base concluída, antes da execução do revestimento asfáltico, objetivando conferir coesão superficial, impermeabilização e permitir condições de aderência entre esta e o revestimento a ser executado. (DNIT 144/2014-ES).

A medição deve ser calculada em metros quadrados, considerando a área efetivamente executada e a largura média, dada pelo cálculo das estacas.

#### 2.3.3.6. Tratamento superficial

O tratamento superficial pode ser Simples, Duplo ou Triplo. É a camada de revestimento do pavimento constituída de aplicação de uma, duas ou três camadas de ligante asfáltico, respectivamente, cada uma coberta por agregado mineral e submetida à compressão. (Normas DNIT 146/2012-ES, 147/2012-ES e 148/2012-ES).

A medição deve ser calculada em metros quadrados, considerando a área efetivamente executada e a largura média, dada pelo cálculo das estacas.

#### 2.3.3.7. Aquisição e transporte de material betuminoso

Os serviços de aquisição e transporte de material betuminoso são obtidos diretamente dos serviços de imprimação e tratamento superficial, conforme normas DNIT 144/2014-ES, 146/2012-ES, 147/2012-ES e 148/2012-ES.

A quantidade de material é calculada aplicando-se o fator de toneladas por metro quadrado sobre a área executada.

Já o cálculo do transporte, também chamado de momento do transporte, deve ser medido com base na distância entre a jazida e a média do segmento de estaca.

#### 2.3.3.8. Varredura da superfície

A varredura da superfície é realizada em dois momentos: após a imprimação e após a aplicação do TSD. A quantidade do serviço é medida em metros quadrados, a partir da área de imprimação e da cobertura TSD. 

### 2.3.4. Medir Drenagem

Os serviços de drenagem incluem uma série de etapas para instalação dos dispositivos de drenagem, como bueiros, bocas de lobo etc.

Os dispositivos possuem dimensões pré-definidas em projeto, assim como suas localizações nas estacas. Assim, o sistema deve criticar situações inconsistentes, como por exemplo: 

* Instalação de um bueiro em local onde não houve escavação.

* Escavação \- medida em metros cúbico, calculado a partir do comprimento do corpo, largura escavada e a profundidade média.  
* Reaterro \- medido em conjunto com a escavação, considerando a diferença entre o volume escavado e o volume dos tubos somado ao lastro de espessura.  
* Colchão drenante  
* Bueiro  
* Caixa coletora  
* Valeta  
* Dissipador de energia

### 2.3.5. Medir Sinalização

A medição da sinalização de obras rodoviárias envolve os serviços de:

* pinturas de faixas, setas e zebrados;  
* instalação de tachas e tachões;  
* placas de sinalização vertical.

#### 2.3.5.1. Pinturas de faixas, setas e zebrados

O serviço de pintura de faixas, setas e zebrados é medido em metros quadrados dado pela área de pintura. O cálculo é obtido do produto do comprimento da linha multiplicado pela largura da faixa. Como há vários tipos de linhas de sinalização e tipos de seccionamento, aplica-se um fator dependendo do tipo.

#### 2.3.5.2. Tachas e tachões

As tachas são medidas por unidades fixadas em quantitativo definido em projeto. O cálculo é obtido pelo comprimento do trecho de estacas, dividido pela cadência, ou seja, número de tachas a cada N metros.

#### 2.3.5.3. Placas de sinalização vertical

A instalação de sinalização vertical envolve alguns serviços como:

* Fornecimento de placa ou painel, pela área na qual foi efetivamente aplicada a mensagem, em metros quadrados, podendo incluir a instalação de suporte.  
* Fornecimento de suporte, por unidade;  
* Instalação de suporte, por unidade;

A medição é feita considerando cada placa instalada, seu tipo e localização na obra (estaca \+ fração). Cada placa possui uma área metálica pré-definida, de acordo com seu tipo.

A localização e os tipos de placas vêm definidos do projeto executivo e, portanto, a medição permite apenas apontar quais delas foram instaladas.

A medição do suporte está atrelada à instalação das placas.

## 2.4. Lançar medição de serviços de obras de arte especial

A medição de obras de pontes e viadutos envolve cálculos de volume de materiais dos mais variados formatos, quantidade de aço, transporte da matéria-prima. O contrato de construção de uma ponte ou viaduto pode compreender serviços relacionados a obras rodoviárias, como relacionadas ao encabeçamento. Além disso, existe a necessidade de medição de serviços preliminares compreendendo instalações de canteiro, mobilização e desmobilização de pessoal e de equipamentos, e placa da obra.

Geralmente, os serviços a serem medidos são agrupados pelas partes que comporão o ativo, como: infraestrutura, mesoestrutura, superestrutura e acabamento.

![image5](assets/image5.png)

Podemos destacar alguns dos serviços mais pertinentes na execução das obras de arte especiais:

* Fôrmas (DNIT 120/2009-ES) \- Moldes provisórios destinados a receber e conter o concreto, enquanto endurece.  
  * Medição: metro quadrado de superfície colocada.  
  * É considerada uma reutilização de no máximo duas vezes.  
* Concreto (DNIT 117/2009-ES)  
  * O concreto é utilizado em várias estruturas da obra e a quantidade é pré-determinada em projeto com base na soma de todas partes que compõem as estruturas.  
  * Medição: volume em metros cúbicos de concreto lançado no local.  
* Aço  
  * Vários serviços que envolvem estruturas em aço ou que utilizam aço em sua composição. O contrato define de antemão a quantidade de aço a ser utilizada, bem como em quais estruturas.  
  * Medição: peso em quilogramas das estruturas utilizadas.

Como o projeto executivo define todas as estruturas da obra, indicando a quantidade de materiais e serviços necessários para a construção de cada parte, o sistema de medição deve permitir que todas as estruturas sejam previamente cadastradas de forma que a medição apenas possa indicar os itens que vão sendo concluídos ou parcialmente entregues, se assim o contrato permitir.

## 2.5. Verificar crítica

A crítica da medição é uma conferência automática do sistema sobre as informações lançadas na medição. Ao concluir a análise, o sistema deve apresentar uma lista dos erros, discrepância ou avisos encontrados para o usuário. 

A análise deve identificar:

* Quantidades lançadas acima do previsto em projeto.   
* Serviços não medidos quando outros serviços relacionados ao mesmo constem na medição. Por exemplo:   
  * medir a imprimação mas não medir o fornecimento de material betuminoso.  
* Grupos de serviço cujo andamento físico está discrepante do cronograma em percentual maior que ±5%.

## 2.6. Revisar a medição

A revisão da medição deve permitir que o usuário possa ter uma visão geral da mesma, bem como verificar detalhes que permitam identificar erros ou discrepâncias, possibilitando que ele compare com medições anteriores.

A revisão deve fornecer as seguintes funcionalidades:

* Visualizar medição  
* Finalizar medição

### 2.6.1. Visualizar medição

Permitir visualizar a medição em andamento ou uma anterior já cadastrada.

A visualização consiste em mostrar os quantitativos executados, bem como o saldo a executar e o total acumulado de cada serviço. Da mesma forma, mostrar o percentual da execução.

Juntamente com os quantitativos, deve mostrar o valor financeiro medido e acumulado, bem como o saldo.

Deve permitir a visualização do percentual por grupo de serviço. 

A visualização deve permitir exportar nos formatos PDF e Excel.

O usuário externo, da Executora, deve ter acesso apenas aos seus contratos. 

O sistema deve permitir a visualização da obra no croqui, identificando os serviços que foram executados nos trechos.

### 2.6.2. Finalizar medição

Para evitar que a medição seja alterada acidentalmente após a revisão e pela necessidade de permanecer inalterada para a aprovação, é necessário que o sistema permita que o usuário finalize a medição.

Estando finalizada, enquanto a medição não for aprovada ou reprovada, a medição poderá ser reaberta pelo usuário para alterações, necessitando realizar uma nova medição.

Após acionar a função de Finalizar a Medição, o sistema deve apresentar uma relação dos erros e alertas, caso existam. O usuário deve declarar estar ciente dos erros e alertas apresentados, marcando uma caixa de seleção com a declaração.

Para finalização da medição, o usuário deve realizar a assinatura digital da medição.

O sistema deve registrar no histórico da medição a data e hora desta ação, bem como o usuário que finalizou.

O sistema deve notificar os usuários identificados para aprovação da medição por meio de envio de e-mail e no mural do Sinfralog.

## 2.7. Aprovar medição

A aprovação da medição envolve um ou mais atores, podendo ser a Supervisora, o Fiscal do Contrato, o Superintendente ou o Secretário Adjunto. O sistema deve permitir que se configure o fluxo de aprovação por obra, possibilitando que se copie de algum contrato de referência.

Os aprovadores devem visualizar a medição, com os quantitativos informados, valores da medição e acumulados, e percentual executado. Também o sistema deve possibilitar que eles visualizem outras medições para consulta ou comparação.

Além disso, o sistema deve apresentar a relação de alertas e erros da medição e a relação dos usuários que já assinaram a medição com a respectiva data e hora. 

Para habilitar a ação de aprovar a medição, o aprovador deve prover uma declaração de que está ciente das informações apresentadas, por meio da marcação de uma caixa de seleção com estes dizeres.

Estando de acordo, o usuário aprovador deve selecionar “Aprovar medição”. A partir daí, o sistema solicita a assinatura digital do usuário.

### 2.7.1. Reprovar Medição

Após análise da medição, o usuário aprovador caso queira reprovar a medição, deve selecionar “Reprovar medição”. Ao selecionar esta opção, o sistema deve disponibilizar uma caixa de texto em que o aprovador poderá descrever os motivos da reprovação.

Visando trazer eficiência e mitigar erros, o sistema pode permitir que o usuário aprovador indique apenas os itens de serviço ou grupo que precisam ser revisados. Caso outros itens já aprovados anteriormente sejam modificados, o sistema deve destacá-los ao usuário aprovador.

Ao reprovar a medição, o sistema deve registrar no histórico da medição a data e hora desta ação, bem como o nome e login do usuário que reprovou.

O sistema deve notificar os usuários relacionados na medição que já haviam assinado, por meio de envio de e-mail e constar no mural do Sinfralog de cada usuário.

### 2.7.2. Corrigir Medição Reprovada

Ao reprovar a medição, o sistema deve criar uma nova versão da medição reprovada e abrir para edição pelo usuário inicial.

Nesta nova versão, o usuário deverá realizar novamente a revisão e finalização, e submeter para nova aprovação.

# 3. CONSIDERAÇÕES FINAIS

Este documento visa especificar um sistema de cálculo de quantitativos de medições que permita dispensar o uso de planilhas eletrônicas auxiliares, garantindo que os totais gerados possam ser detalhados, obtendo as memórias de cálculo, além de permitir a amarração dos serviços entre si e nos locais que devem acontecer.

Importante indicar que a solução especificada neste documento poderia ser atendida por meio da implementação da estratégia **BIM**, especificamente nas dimensões 4D e 5D (tempo e custos, respectivamente).

O BIM (ou *Building Information Modeling*) disciplina o uso das informações relacionadas durante todo o ciclo de vida de um empreendimento, desde o projeto, construção, manutenção e demolição. A modelagem de uma obra seguindo a estratégia BIM permite que a execução da obra seja acompanhada de forma virtual, passo a passo, bem como os quantitativos de materiais e serviços sejam automaticamente calculados e disponibilizados.

A SINFRA-MT foi a primeira instituição pública do país que lançou um edital de projetos de rodovias utilizando a plataforma BIM, em 2017[^2]. Contudo, observa-se que a adoção não se concretizou na Secretaria. 

O Governo Federal, por meio do Decreto Nº 9.377 de 17/05/2018 instituiu a Estratégia BIM BR, que tem por finalidade a promover um ambiente adequado ao investimento em BIM e sua difusão no País. E, a partir do Decreto Nº 10.306 de 02/04/2020 tornou obrigatório o uso pelas entidades da administração pública federal. 

Diante disso, os custos da aquisição ou implementação de sistema de cálculo de quantitativos de medição deve levar em consideração a iminência da adoção do BIM na execução direta ou indireta de obras e serviços de engenharia pela SINFRA-MT, se não agora, nos próximos anos. 

Cuiabá, 28 de setembro de 2023.

(assinatura eletrônica)  
RICIDLEIV ALEXANDRE DA SILVA TONDATTO  
Analista Administrativo – Analista de TI (Matrícula 140155\)

[^1]: 	https://www.iomat.mt.gov.br/legislacao/ver/1476297

[^2]: 	 https://www.sinfra.mt.gov.br/-/8452919-mt-e-o-1-estado-do-brasil-a-lancar-edital-de-projetos-em-3d-para-rodovias
