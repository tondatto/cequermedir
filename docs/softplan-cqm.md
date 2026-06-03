# Especificação de Requisitos do módulo CQM do sistema SIDER

1. Permite o cadastro de segmentos da obra, permitindo o registro dos estaqueamentos, no qual são informadas as estacas inicial e final dos trechos, bem como as estacas de igualdade que houver. Este recurso permite o cálculo automático da distância entre quaisquer estacas de uma obra.

2. Permite a definição das amarrações da obra, informando o estaqueamento dos dois segmentos amarrados e a distância entre eles.

3. Permite o cadastro dos grupos de estaca, contendo informações da sua descrição, estaqueamento inicial, estaqueamento final, centro geométrico e distância lateral do segmento. Também para cada tipo de serviço (ex.: corte, aterro etc.) são definidos os volumes de projeto. Os volumes de projetos devem ser autorizados.

4. Permite o cadastro de tipos de serviço, no qual são armazenados os tipos de serviços que podem ser executados na terraplanagem, como corte, rebaixo, remoção, aterro, empréstimo, etc. No cadastro de grupos de estaca são definidos a posição e o tamanho de cada corte, aterro ou qualquer outro tipo de serviço executado na terraplanagem.

5. Permite o cadastro de associação de tipos de serviço aos serviços do contrato, utilizado para associar os tipos de serviço, como cortes e aterros aos serviços do contrato. Este cadastro permite ao sistema apontar no boletim de medição, os serviços executados num corte, empréstimo ou aterro, conforme a categoria (1ª, 2ª ou 3ª) dos materiais e a distância média de transporte.

6. Permite o cadastro das planilhas de cubação e volume geométrico dos serviços de terraplenagem.

7. Permite a classificação de materiais em 1ª, 2ª ou 3ª categoria por meio dos quantitativos ou percentuais dos volumes de corte da terraplenagem.

8. Permite a distribuição dos cortes medidos em terraplenagem para os grupos de estacas ou para as planilhas de cubação/volumes geométricos de aterros, para que o sistema calcule a distância de transporte entre a origem e o destino da distribuição.

9. Permite a realização da medição de quaisquer serviços do contrato, em qualquer unidade de medida. Esse recurso permite também a utilização de uma planilha de área ou cubação ou ainda a associação de figuras geométricas predeterminadas ao serviço medido.

10. Permite a medição de serviços de quantidades sem estaca. Esta função é utilizada para registrar a medição dos serviços executados na obra, na qual é informada apenas a quantidade do serviço.

11. Permite o envio dos quantitativos medidos dos serviços do contrato para o Sistema de Medições de Obras para fornecer ao gestor e/ou fiscal do contrato a possibilidade de conferência da medição por meio do relatório de quantidades executadas e posterior aprovação da medição.

12. Permite a emissão de um relatório contendo a associação dos tipos de serviço de corte e aterro com os serviços do contrato.

13. Permite a visualização dos dados de possíveis inconsistências da medição onde a extensão total dos segmentos for diferente da extensão total das regiões administrativas, onde os volumes de terraplanagem não foram totalmente distribuídos e, onde existem volumes de terraplanagem que não estão associados aos serviços do contrato.

14. Permite a emissão de um relatório contendo as quantidades executadas dos serviços do contrato na medição selecionada.

15. Permite a emissão de um relatório contendo os volumes de terraplenagem das planilhas de cubação e volumes geométricos de determinada obra, medição e contrato, apresentando os grupos de estacas vinculados e também o tipo de serviço de corte ou aterro do volume.

16. Permite a emissão de um relatório contendo a distribuição dos cortes para os aterros de terraplenagem realizados na medição.

17. Permite a emissão de um relatório contendo a execução dos serviços vinculados aos diversos tipo de planilhas (geométricas, cubação, área, etc.), detalhando a descrição dos serviços, medição em que os mesmos foram executados, estaqueamento e quantitativos executados.

18. Permite o cadastro de jazidas, contendo informações da sua descrição, sigla, proprietário, ponto de referencia e a distânica lateral. A informação de jazida é utilizada para no lançamento de medição de indenização de jazidas. A jazida pde ser utilizada posteriormente na medição de momento de transporte e indenização de jazida.

19. Permite definir se a obra vai ser referenciada/executada por KM (1.000 metros) ou Estaca (20 metros).

20. Permite a medição de momento de transporte de materiais, contendo informações da descrição do material, jazida (pré-cadastrada), estaqueamento inicial e final onde o material é depositado. Do centro geometrico do local onde o material é depositado até o ponto de referência da jazida é calculado a distância. Também é informado o volume e a densidade do material transportado. Em função do volume e da distância é calculado o momento de transporte.

21. Permite a medição de veículos por KM rodado, onde é informado o período de utilização do veículo, placa do veículo, KM inicial, KM final e KM percorrido (calculado em função do KM inicial e final), marca/modelo do veículo e município de destino. O valor medido será o valor percorrido.

22. Permite a medição por planilhas multiplas, onde primeiramente são cadastradas as planilhas com descrição, estaqueamento inicial e final, lado, comprimento (calculado em função do estaquemento inicial e final), largura, área (calculada em função do comprimento e largura), espessura, volume (calculado em função da área e espessura), densidade e quantidade (calculada em função da quantidade e densidade). Também são vinculados os serviços e os valores (totais das extensões, áreas, volumes e pesos) utilizados na medição.

23. Permite a medição de indenização de jazidas (serviços indenizáveis), contendo informações da data do serviço, jazida (pré-cadastrada), proprietário da jazida, quantidade aplicada, valor por m3 da jazida, valor total (calculado em função da quantidade e valor) e valor total com BDI (calculado em função do valor total e percentual de BDI da jazida - parametrizado por obra).

24. Permite a medição de Material Betuminoso (serviços indenizáveis), contendo informações da natureza do serviço (aquisição, transporte, aquisição/transporte e serviços terceirizados), nº da nota fiscal, data da nota fiscal, nome da transportadora, nome do fornecedor, descrição do material ou serviço, quantidade, valor da nota fiscal, valor total (calculado em função do valor da NF e o percentual de BDI da natureza do serviço do material betumisoso - parametrizado por obra).

25. Permite a medição de Hora de equipamento (serviço indenizáveis), contendo informações da data do serviço, município, equipamento utilizado,  valor e quantidade da hora produtiva, valor e quantidade da hora improdutiva, ano de fabricação do veiculo, fator de depreciação, valor total (calculado em função da hora produtiva, improdutiva e depreciação).

26. Permite o controle do status da medição (aberta, encerrada. revisada e aprovada), bem como permite as validações das informações básicas da obra e as inconsistências dos lançamentos das medições dos serviços: limites dos municípios, associação de serviços ao tipo de serviços, distribuição de material da origem (corte) ao destino (aterro), quantidades medidas que ultrapassam as quantidades contratadas.

27. Permite a emissão de um relatório contendo informações resumidas da medição, onde é exibido uma lista de serviços e suas quantidades executadas (da medição e acumulada).

28. Permite a emissão de um relatório contendo as informações dos locais e segmentos cadastrados.

29. Permite a emissão de um relatório contendo as informações dos grupos de estacas cadastrados para a medição da terraplanagem.

30. Permite a emissão de um relatório contendo os valores executados por municípios.

31. Permite a emissão de um relatório contendo o transporte de materiais (momento de transporte).

32. Permite a emissão de um relatório contendo as aquisições dos materiais betuminosos (serviços indenizáveis).

33. Permite a emissão de um relatório contendo os transportes dos materiais betuminosos (serviços indenizáveis).

34. Permite a emissão de um relatório contendo as indenizações de jazidas (serviços indenizáveis).

35. Permite a emissão de um relatório contendo os serviços terceirizados (serviços indenizáveis).

36. Permite a emissão de um relatórios com as validações das informações básicas da obra e as inconsistências dos lançamentos das medições dos serviços.