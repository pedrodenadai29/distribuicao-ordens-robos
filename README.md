# Distribuição de Ordens de Produção para Robôs de Solda

**Visibilidade:** pública · **Branch principal:** `main` · **Categoria:** ferramenta Python de manufatura e análise

Ferramentas em Python para distribuir ordens de produção entre robôs de solda, gerar relatórios diários de ocupação e acompanhar historicamente o percentual de ordens direcionadas à automação.

## Visão geral

O projeto possui dois scripts complementares:

1. **`Relatorio-das-Ordens-dos-Robos.py`** — lê a programação de ordens e o cadastro de peças, identifica as ordens compatíveis com robôs e distribui a carga entre os equipamentos configurados.
2. **`Grafico-da-Utilizacao-dos-Robos.py`** — lê os relatórios PDF diários, extrai o percentual de ordens alocadas aos robôs e gera um gráfico histórico.

### Distribuição diária

- Considera nove robôs configurados no código, com regras de direcionamento para equipamentos específicos e robôs gerais.
- Agrupa ordens semelhantes e distribui a carga dos robôs gerais pelo menor tempo acumulado.
- Considera **528 minutos disponíveis por robô/dia**.
- Mantém ordens não alocadas quando não há capacidade suficiente ou quando a ordem não pode ser direcionada conforme as regras configuradas.
- Gera um gráfico de tempo trabalhado e ocioso e um relatório PDF com ordens alocadas, ordens não alocadas e resumo da programação.

### Análise histórica

O segundo script percorre os PDFs de uma pasta, identifica a data no nome do arquivo e extrai o percentual informado no resumo do relatório. O gráfico apresenta os valores históricos, média móvel de sete relatórios, tendência linear, maior valor e menor valor.

## Arquivos do projeto

| Arquivo | Finalidade |
| --- | --- |
| `Relatorio-das-Ordens-dos-Robos.py` | Distribuição diária e geração do PDF. |
| `Grafico-da-Utilizacao-dos-Robos.py` | Consolidação histórica dos PDFs e gráfico de tendência. |
| `pecas-robo.csv` | Exemplo sintético do cadastro de peças e tempos por unidade. |
| `ORDENS-REFERENTE-A-17.04.2025.ods` | Exemplo de arquivo de programação ODS. |

## Entradas e formato esperado

### Cadastro de peças — CSV

O script principal lê um CSV separado por ponto e vírgula, com os cabeçalhos:

~~~csv
id;tempo
357079113;480
357366105;480
~~~

- `id`: código do item. O script converte o valor para texto após a leitura; como o Pandas pode inferir números antes dessa conversão, códigos com zeros à esquerda devem ser tratados com cuidado. Para preservá-los com garantia, altere a leitura para `pd.read_csv(caminho_csv, delimiter=';', dtype={'id': str})`.
- `tempo`: tempo de fabricação por unidade, em minutos.

O arquivo de exemplo versionado chama-se `pecas-robo.csv`, mas o código procura `peças_robô.csv` na Área de Trabalho do usuário. Antes de executar, copie o exemplo para a Área de Trabalho e renomeie-o exatamente para `peças_robô.csv`, ou ajuste a constante `CAMINHO_CSV` no script.

### Programação — ODS

O arquivo ODS deve conter, na primeira planilha, as colunas `item`, `Descrição`, `Qt. Ordem` e `Início`. O script calcula uma data três dias úteis à frente e procura um arquivo com o padrão:

~~~text
ORDENS REFERENTE A DD.MM.YYYY.ods
~~~

O caminho do ODS está fixado no código em `./dados`. O arquivo de exemplo do repositório usa hífens no nome; para execução, renomeie a cópia conforme o padrão acima e ajuste o caminho no script se o usuário ou diretório forem diferentes.

## Instalação

Requer Python e as bibliotecas utilizadas pelos dois scripts:

~~~bash
python -m venv .venv
.venv\\Scripts\\activate
pip install pandas matplotlib fpdf pyexcel-ods PyPDF2 numpy
~~~

## Executar a distribuição diária

1. Prepare o CSV e o ODS nos caminhos e nomes esperados.
2. Ajuste no código os caminhos absolutos que ainda apontam para `./dados`, caso necessário.
3. Execute:

~~~bash
python Relatorio-das-Ordens-dos-Robos.py
~~~

O script gera na Área de Trabalho configurada:

- `Tempo_Robôs_DD_MM_YYYY.png` — gráfico de ocupação dos robôs.
- `Peças_e_Componentes_Relatório_Ordens_DD_MM_YYYY.pdf` — relatório diário.

Os caminhos de saída também estão fixados no código e precisam ser ajustados em outro computador.

## Executar a análise histórica

1. Crie a pasta `relatorios-robo` no caminho configurado no script.
2. Coloque nela os PDFs diários gerados pelo primeiro script. Os nomes precisam conter a data no formato `DD_MM_YYYY`.
3. Ajuste `folder_path` no script para o diretório correto.
4. Execute:

~~~bash
python Grafico-da-Utilizacao-dos-Robos.py
~~~

O gráfico consolidado será salvo na Área de Trabalho como `Grafico-da-Utilização-dos-Robos.png`.

## Referências visuais





## Premissas e limitações

- Os robôs, tempos por peça, regras de direcionamento, robôs inativos e capacidade diária são parametrizados diretamente no código.
- A distribuição é baseada nas regras atuais do script e nos tempos cadastrados; não representa uma integração em tempo real com o APS ou ERP.
- Os caminhos de entrada e saída possuem referências locais específicas do Windows e precisam ser configurados antes de executar em outro ambiente.
- O CSV de exemplo é uma base de referência. Atualize-o com os códigos e tempos vigentes antes de utilizar o resultado no planejamento.

## Publicação segura — 13/12/2026

Os arquivos de entrada incluídos nesta versão contêm somente exemplos sintéticos. Imagens, PDFs e planilhas operacionais anteriores foram retirados da árvore atual. Gráficos e relatórios podem ser gerados localmente com os exemplos. Dados reais devem ficar em pasta local ignorada pelo Git. A remoção da versão atual **não remove cópias dos commits antigos**; a auditoria de histórico registra essa pendência separadamente.

`ROBOS_CSV`, `ROBOS_ODS`, `ROBOS_DIRETORIO` e `ROBOS_RELATORIOS` permitem configurar entradas e saídas. Sem configuração, são usados os exemplos sintéticos versionados; saídas ficam em `dados/`. Códigos e nomes de robôs da demonstração foram substituídos de forma consistente.
