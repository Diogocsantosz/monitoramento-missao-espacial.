# Sistema de Monitoramento de Missão Espacial Experimental 

Solução em Python desenvolvida para o monitoramento inteligente de dados de telemetria simulados de uma missão aeroespacial (Global Solution - FIAP). O sistema armazena os dados em uma matriz de ciclos, analisa anomalias em tempo real e gera um relatório com o cálculo do risco operacional.

##  Recursos Utilizados
* **Linguagem:** Python 3.12
* **Estruturas:** Listas, Matrizes (Listas compostas), Dicionários, Funções, Condicionais (`if/elif/else`) e Loops de repetição (`for`).
* **Ambiente:** PyCharm / msys64

##  Regras de Negócio (Limites Operacionais)
* **Temperatura Segura:** Entre -50.0°C e 120.0°C

##  Evidências de Execução
O sistema foi testado e executado com sucesso, apresentando a seguinte estrutura de funcionamento:
1. Leitura individual de ciclos de telemetria.
2. Disparo de alertas automáticos quando os parâmetros saem da normalidade.
3. Exibição do Relatório Final Consolidado com cálculo de risco e status da missão.