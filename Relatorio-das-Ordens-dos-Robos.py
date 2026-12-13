from datetime import datetime, timedelta
from pyexcel_ods import get_data
import matplotlib.pyplot as plt
from fpdf import FPDF
import pandas as pd
import os

PASTA_PROJETO = os.path.dirname(os.path.abspath(__file__))
PASTA_DADOS = os.environ.get('ROBOS_DIRETORIO', os.path.join(PASTA_PROJETO, 'dados'))
os.makedirs(PASTA_DADOS, exist_ok=True)

# Constantes
TEMPO_TRABALHO_DIARIO = 528  # Já está incluso o tempo descontado de almoço (60 minutos)
data_hoje = datetime.now().strftime('%Y-%m-%d')

# Define o caminho para o arquivo na área de trabalho
desktop_path = os.environ.get('ROBOS_CSV', os.path.join(PASTA_PROJETO, 'pecas-robo.csv'))

# Utilize o caminho para ler o arquivo
CAMINHO_CSV = desktop_path

# Dados dos robôs
ROBOS_NOMES = [
    'ROBO_DEMO_01', 'ROBO_DEMO_07', 'ROBO_DEMO_08', 'ROBO_DEMO_04', 'ROBO_DEMO_03', 'ROBO_DEMO_05', 'ROBO_DEMO_06', 'ROBO_DEMO_02', 'ROBO_DEMO_09'
]

# São as peças específicas feitas nos robôs específicos
ordens_ESPECIFICOS = {

    # Faz acionamento indireto (tesoura)
    '900001508': 'ROBO_DEMO_01', '900001503': 'ROBO_DEMO_01', '900001510': 'ROBO_DEMO_01',

    # Faz tampa pantográfica
    '900007705': 'ROBO_DEMO_05',

    # Faz de fixação do pé mecânico e outras peças.
    '0376072301': 'ROBO_DEMO_03', '0376072302': 'ROBO_DEMO_03', '0376072303': 'ROBO_DEMO_03', '0376072306': 'ROBO_DEMO_03',
    '0376072309': 'ROBO_DEMO_03', '0359043430': 'ROBO_DEMO_03', '0359043453': 'ROBO_DEMO_03', '0359043413': 'ROBO_DEMO_03',
    '0359043422': 'ROBO_DEMO_03', '0359043408': 'ROBO_DEMO_03', '0359043474': 'ROBO_DEMO_03', '0359064101': 'ROBO_DEMO_03',
    '0376075306': 'ROBO_DEMO_03', '0376075302': 'ROBO_DEMO_03', '0376075206': 'ROBO_DEMO_03', '0376075202': 'ROBO_DEMO_03',
    '0376075204': 'ROBO_DEMO_03',

   # Faz painel e tampa
    '900003302': 'ROBO_DEMO_02', '900003307': 'ROBO_DEMO_02', '900003310': 'ROBO_DEMO_02', '900003501': 'ROBO_DEMO_02',
    '900003503': 'ROBO_DEMO_02', '900003603': 'ROBO_DEMO_02', '900003706': 'ROBO_DEMO_02', '900003707': 'ROBO_DEMO_02',
    '900003711': 'ROBO_DEMO_02', '900003901': 'ROBO_DEMO_02', '900003902': 'ROBO_DEMO_02', '900003903': 'ROBO_DEMO_02',
    '900003910': 'ROBO_DEMO_02', '900003911': 'ROBO_DEMO_02', '900002101': 'ROBO_DEMO_02', '900002105': 'ROBO_DEMO_02',
    '900002401': 'ROBO_DEMO_02', '900003301': 'ROBO_DEMO_02', '900003317': 'ROBO_DEMO_02', '900003304': 'ROBO_DEMO_02',
    '900003110': 'ROBO_DEMO_02', '900004501': 'ROBO_DEMO_02', '900008723': 'ROBO_DEMO_02', '900008722': 'ROBO_DEMO_02',
    '900004605': 'ROBO_DEMO_02', '900004606': 'ROBO_DEMO_02', '900004613': 'ROBO_DEMO_02', '900008727': 'ROBO_DEMO_02',
    '900003315': 'ROBO_DEMO_02', '900002913': 'ROBO_DEMO_02', '900003133': 'ROBO_DEMO_02', '900002201': 'ROBO_DEMO_02',
    '900007402': 'ROBO_DEMO_02', '900007532': 'ROBO_DEMO_02', '900007918': 'ROBO_DEMO_02', '900001608': 'ROBO_DEMO_02',
    '900001607': 'ROBO_DEMO_02', '900001602': 'ROBO_DEMO_02', '900003312': 'ROBO_DEMO_02', '900002107': 'ROBO_DEMO_02',
    '900004206': 'ROBO_DEMO_02', '900007705': 'ROBO_DEMO_02', '900007819': 'ROBO_DEMO_02', '900002108': 'ROBO_DEMO_02',
    '900009202': 'ROBO_DEMO_02', '900003405': 'ROBO_DEMO_02', '900003321': 'ROBO_DEMO_02', '900003709': 'ROBO_DEMO_02',
    '900003603': 'ROBO_DEMO_02', '900003901': 'ROBO_DEMO_02', '900003902': 'ROBO_DEMO_02', '900003501': 'ROBO_DEMO_02',
    '900003118': 'ROBO_DEMO_02', '900003414': 'ROBO_DEMO_02', '900004505': 'ROBO_DEMO_02', '900007302': 'ROBO_DEMO_02',
    '900003311': 'ROBO_DEMO_02', '900003323': 'ROBO_DEMO_02', '900003324': 'ROBO_DEMO_02', '900003327': 'ROBO_DEMO_02',
    '900003328': 'ROBO_DEMO_02', '900003329': 'ROBO_DEMO_02', '900003330': 'ROBO_DEMO_02', '900003401': 'ROBO_DEMO_02',
    '900003402': 'ROBO_DEMO_02', '900003423': 'ROBO_DEMO_02', '900003424': 'ROBO_DEMO_02', '900003426': 'ROBO_DEMO_02',
    '900004001': 'ROBO_DEMO_02', '900004201': 'ROBO_DEMO_02', '900004202': 'ROBO_DEMO_02', '900004209': 'ROBO_DEMO_02',
    '900003504': 'ROBO_DEMO_02', '900003602': 'ROBO_DEMO_02', '900003605': 'ROBO_DEMO_02', '900003607': 'ROBO_DEMO_02',
    '900003609': 'ROBO_DEMO_02', '900003610': 'ROBO_DEMO_02', '900003702': 'ROBO_DEMO_02', '900003703': 'ROBO_DEMO_02',
    '900003705': 'ROBO_DEMO_02', '900003717': 'ROBO_DEMO_02', '900003801': 'ROBO_DEMO_02', '900003803': 'ROBO_DEMO_02',
    '900003807': 'ROBO_DEMO_02', '900003811': 'ROBO_DEMO_02', '900004402': 'ROBO_DEMO_02', '900004702': 'ROBO_DEMO_02',
    '900004711': 'ROBO_DEMO_02', '900005005': 'ROBO_DEMO_02', '900003101': 'ROBO_DEMO_02', '900003102': 'ROBO_DEMO_02',
    '900003103': 'ROBO_DEMO_02', '900003104': 'ROBO_DEMO_02', '900003105': 'ROBO_DEMO_02', '900003107': 'ROBO_DEMO_02',
    '900003109': 'ROBO_DEMO_02', '900003111': 'ROBO_DEMO_02', '900003112': 'ROBO_DEMO_02', '900003113': 'ROBO_DEMO_02',
    '900003115': 'ROBO_DEMO_02', '900003116': 'ROBO_DEMO_02', '900003119': 'ROBO_DEMO_02', '900003120': 'ROBO_DEMO_02',
    '900003122': 'ROBO_DEMO_02', '900003123': 'ROBO_DEMO_02', '900003124': 'ROBO_DEMO_02', '900003125': 'ROBO_DEMO_02',
    '900003126': 'ROBO_DEMO_02', '900003127': 'ROBO_DEMO_02', '900003128': 'ROBO_DEMO_02', '900003129': 'ROBO_DEMO_02',
    '900003130': 'ROBO_DEMO_02', '900003131': 'ROBO_DEMO_02', '900003132': 'ROBO_DEMO_02', '900003303': 'ROBO_DEMO_02',
    '900003305': 'ROBO_DEMO_02', '900003308': 'ROBO_DEMO_02', '900003313': 'ROBO_DEMO_02', '900003314': 'ROBO_DEMO_02',
    '900003316': 'ROBO_DEMO_02', '900003318': 'ROBO_DEMO_02', '900003319': 'ROBO_DEMO_02', '900003320': 'ROBO_DEMO_02',
    '900003322': 'ROBO_DEMO_02', '900003325': 'ROBO_DEMO_02', '900003326': 'ROBO_DEMO_02', '900003403': 'ROBO_DEMO_02',
    '900003404': 'ROBO_DEMO_02', '900003417': 'ROBO_DEMO_02', '900003418': 'ROBO_DEMO_02', '900003425': 'ROBO_DEMO_02',
    '900003427': 'ROBO_DEMO_02', '900003714': 'ROBO_DEMO_02', '900003716': 'ROBO_DEMO_02', '900004203': 'ROBO_DEMO_02',
    '900004204': 'ROBO_DEMO_02', '900004207': 'ROBO_DEMO_02', '900004211': 'ROBO_DEMO_02', '900004212': 'ROBO_DEMO_02',
    '900004226': 'ROBO_DEMO_02', '900004228': 'ROBO_DEMO_02', '900004229': 'ROBO_DEMO_02', '900004231': 'ROBO_DEMO_02',
    '900004308': 'ROBO_DEMO_02', '900004704': 'ROBO_DEMO_02', '900004705': 'ROBO_DEMO_02', '900004710': 'ROBO_DEMO_02',
    '900004712': 'ROBO_DEMO_02', '900004803': 'ROBO_DEMO_02', '900005201': 'ROBO_DEMO_02', '900005202': 'ROBO_DEMO_02',
    '900005203': 'ROBO_DEMO_02', '900005204': 'ROBO_DEMO_02', '900005205': 'ROBO_DEMO_02', '900005206': 'ROBO_DEMO_02',
    '900005506': 'ROBO_DEMO_02', '900005606': 'ROBO_DEMO_02', '900005701': 'ROBO_DEMO_02', '900005702': 'ROBO_DEMO_02',
    '900006902': 'ROBO_DEMO_02', '900007039': 'ROBO_DEMO_02', '900007102': 'ROBO_DEMO_02', '900007204': 'ROBO_DEMO_02',
    '900007515': 'ROBO_DEMO_02', '900007521': 'ROBO_DEMO_02', '900007545': 'ROBO_DEMO_02', '900007607': 'ROBO_DEMO_02',
    '900007902': 'ROBO_DEMO_02', '900007906': 'ROBO_DEMO_02', '900007921': 'ROBO_DEMO_02', '900007924': 'ROBO_DEMO_02',
    '900007927': 'ROBO_DEMO_02', '900007930': 'ROBO_DEMO_02', '900007934': 'ROBO_DEMO_02', '900008102': 'ROBO_DEMO_02',
    '900008107': 'ROBO_DEMO_02', '900008207': 'ROBO_DEMO_02', '900008302': 'ROBO_DEMO_02', '900008463': 'ROBO_DEMO_02',
    '900008467': 'ROBO_DEMO_02', '900008515': 'ROBO_DEMO_02', '900008614': 'ROBO_DEMO_02', '900008621': 'ROBO_DEMO_02',
    '900008625': 'ROBO_DEMO_02', '900008629': 'ROBO_DEMO_02', '900008802': 'ROBO_DEMO_02', '900009024': 'ROBO_DEMO_02',
    '900009102': 'ROBO_DEMO_02', '900004905': 'ROBO_DEMO_02', '900005005': 'ROBO_DEMO_02', '900003027': 'ROBO_DEMO_02',
    '900003027': 'ROBO_DEMO_02', '900001309': 'ROBO_DEMO_02', '900008002': 'ROBO_DEMO_02', '900004139': 'ROBO_DEMO_02',
    '900002111': 'ROBO_DEMO_02', '900004232': 'ROBO_DEMO_02', '900008712': 'ROBO_DEMO_02', '900003606': 'ROBO_DEMO_02',
    '900002309': 'ROBO_DEMO_02', '900003331': 'ROBO_DEMO_02', '900008723': 'ROBO_DEMO_02', '900004611': 'ROBO_DEMO_02',
    '900008905': 'ROBO_DEMO_02', '900002103': 'ROBO_DEMO_02', '900002402': 'ROBO_DEMO_02', '900007835': 'ROBO_DEMO_02',
    '900007946': 'ROBO_DEMO_02', '900002602': 'ROBO_DEMO_02', '900002602': 'ROBO_DEMO_02', '900002502': 'ROBO_DEMO_02',
    '900002503': 'ROBO_DEMO_02',

    # Não faz painel, apenas tampa
    '900003302': 'ROBO_DEMO_09', '900003307': 'ROBO_DEMO_09', '900003310': 'ROBO_DEMO_09', '900003501': 'ROBO_DEMO_09',
    '900003503': 'ROBO_DEMO_09', '900003603': 'ROBO_DEMO_09', '900003706': 'ROBO_DEMO_09', '900003707': 'ROBO_DEMO_09',
    '900003711': 'ROBO_DEMO_09', '900003901': 'ROBO_DEMO_09', '900003902': 'ROBO_DEMO_09', '900003903': 'ROBO_DEMO_09',
    '900003910': 'ROBO_DEMO_09', '900003911': 'ROBO_DEMO_09', '900003301': 'ROBO_DEMO_09', '900003317': 'ROBO_DEMO_09',
    '900003304': 'ROBO_DEMO_09', '900003110': 'ROBO_DEMO_09', '900004501': 'ROBO_DEMO_09', '900004613': 'ROBO_DEMO_09',
    '900004605': 'ROBO_DEMO_09', '900004606': 'ROBO_DEMO_09', '900003709': 'ROBO_DEMO_09', '900003315': 'ROBO_DEMO_09',
    '900002913': 'ROBO_DEMO_09', '900003133': 'ROBO_DEMO_09', '900007402': 'ROBO_DEMO_09', '900007532': 'ROBO_DEMO_09',
    '900007918': 'ROBO_DEMO_09', '900001608': 'ROBO_DEMO_09', '900001607': 'ROBO_DEMO_09', '900001602': 'ROBO_DEMO_09',
    '900003312': 'ROBO_DEMO_09', '900004206': 'ROBO_DEMO_09', '900007705': 'ROBO_DEMO_09', '900007819': 'ROBO_DEMO_09',
    '900009202': 'ROBO_DEMO_09', '900003405': 'ROBO_DEMO_09', '900008727': 'ROBO_DEMO_09', '900008723': 'ROBO_DEMO_09',
    '900003321': 'ROBO_DEMO_09', '900008722': 'ROBO_DEMO_09', '900004230': 'ROBO_DEMO_09', '900002408': 'ROBO_DEMO_09',
    '900003118': 'ROBO_DEMO_09', '900003414': 'ROBO_DEMO_09', '900004505': 'ROBO_DEMO_09', '900003311': 'ROBO_DEMO_09',
    '900003323': 'ROBO_DEMO_09', '900003324': 'ROBO_DEMO_09', '900003327': 'ROBO_DEMO_09', '900003328': 'ROBO_DEMO_09',
    '900003329': 'ROBO_DEMO_09', '900003330': 'ROBO_DEMO_09', '900003401': 'ROBO_DEMO_09', '900003402': 'ROBO_DEMO_09',
    '900003423': 'ROBO_DEMO_09', '900003424': 'ROBO_DEMO_09', '900003426': 'ROBO_DEMO_09', '900004001': 'ROBO_DEMO_09',
    '900004201': 'ROBO_DEMO_09', '900004202': 'ROBO_DEMO_09', '900004209': 'ROBO_DEMO_09', '900007302': 'ROBO_DEMO_09',
    '900004702': 'ROBO_DEMO_09', '900004711': 'ROBO_DEMO_09', '900004402': 'ROBO_DEMO_09', '900003504': 'ROBO_DEMO_09',
    '900003602': 'ROBO_DEMO_09', '900003605': 'ROBO_DEMO_09', '900003607': 'ROBO_DEMO_09', '900003609': 'ROBO_DEMO_09',
    '900003610': 'ROBO_DEMO_09', '900003702': 'ROBO_DEMO_09', '900003703': 'ROBO_DEMO_09', '900003705': 'ROBO_DEMO_09',
    '900003717': 'ROBO_DEMO_09', '900003801': 'ROBO_DEMO_09', '900003803': 'ROBO_DEMO_09', '900003807': 'ROBO_DEMO_09',
    '900003811': 'ROBO_DEMO_09', '900003027': 'ROBO_DEMO_09', '900003027': 'ROBO_DEMO_09', '900001309': 'ROBO_DEMO_09',
    '900004139': 'ROBO_DEMO_09', '900004232': 'ROBO_DEMO_09', '900008712': 'ROBO_DEMO_09', '900003606': 'ROBO_DEMO_09',
    '900003331': 'ROBO_DEMO_09', '900008723': 'ROBO_DEMO_09', '900004611': 'ROBO_DEMO_09', '900007946': 'ROBO_DEMO_09',

}

# Lista de robôs inativos
# Ex: {'ROBO_DEMO_07', 'ROBO_DEMO_09'}
ROBO_INATIVO = {}

def minutos_para_hms(minutos):
    """Converte minutos para o formato HH:MM:SS."""
    horas = minutos // 60
    minutos_restantes = minutos % 60
    segundos = 0  # Como estamos lidando apenas com minutos, os segundos serão 0
    return f"{horas:02}:{minutos_restantes:02}:{segundos:02}"

def carregar_pecas_robo(caminho_csv):
    """Carrega e processa o arquivo CSV com as peças do robô."""
    df = pd.read_csv(caminho_csv, delimiter=';', dtype={'id': str})
    df['id'] = df['id'].astype(str)
    df['tempo'] = df['tempo'].astype(int)
    return df.to_dict(orient='records')

def obter_nome_arquivo_ods():
    """Gera o nome do arquivo ODS com base na data de hoje mais 4 dias úteis e retorna o caminho completo."""
    hoje = datetime.now()
    dias_uteis = 0
    data_futura = hoje
    # O número 5 representa os dias úteis da semana: SEG(0)/TER(1)/QUA(2)/QUI(3)/SEX(4)
    # Precisa ser mudada a parte "dias_uteis < 4:"
    while dias_uteis < 3:
        data_futura += timedelta(days=1)
        if data_futura.weekday() < 5:  # Segunda a sexta-feira
            dias_uteis += 1

    nome_arquivo = f'ORDENS REFERENTE A {data_futura.strftime("%d.%m.%Y")}.ods'
    caminho_arquivo = os.environ.get('ROBOS_ODS', os.path.join(PASTA_PROJETO, 'ORDENS-REFERENTE-A-17.04.2025.ods'))

    # Imprimir a data futura
    print(f"Data Futura: {data_futura.strftime('%d/%m/%Y')}")
    return caminho_arquivo, data_futura

def ler_ordens_do_ods(caminho_ods):
    """Lê os ordens do arquivo ODS e retorna uma lista de ordens com base nas colunas item, Descrição, Qt. Ordem e Início."""
    ordens = []
    try:
        # Lê o arquivo ODS
        data = get_data(caminho_ods)
        planilha = list(data.values())[0]  # Assume que os dados estão na primeira planilha

        # Cria um DataFrame a partir dos dados da planilha
        df = pd.DataFrame(planilha[1:], columns=planilha[0])

        # Remove espaços extras nos nomes das colunas
        df.columns = df.columns.str.strip()

        # Verifica se as colunas esperadas estão presentes
        colunas_esperadas = ['item', 'Descrição', 'Qt. Ordem', 'Início']
        for coluna in colunas_esperadas:
            if coluna not in df.columns:
                raise ValueError(f"Coluna esperada '{coluna}' não encontrada no arquivo.")

        # Seleciona as colunas 'item', 'Descrição', 'Qt. Ordem' e 'Início'
        df = df[['item', 'Descrição', 'Qt. Ordem', 'Início']]
        df.columns = ['A', 'B', 'C', 'D']

        # Converte e limpa os dados
        df['A'] = df['A'].astype(str).str.replace('.0', '')
        df['B'] = df['B'].astype(str)
        
        # Tratar valores ausentes antes da conversão
        df['C'] = pd.to_numeric(df['C'], errors='coerce').fillna(0).astype(int)
        df['D'] = pd.to_datetime(df['D'], errors='coerce', dayfirst=True)

        ordens = df.to_dict(orient='records')
    except FileNotFoundError:
        print(f"Arquivo '{caminho_ods}' não encontrado.")
    except ValueError as e:
        print(f"Erro de valor: {e}")
    except Exception as e:
        print(f"Erro ao ler o arquivo '{caminho_ods}': {e}")
    return ordens, len(ordens)  # Retorna o comprimento ajustado

def verificar_ordens(pecas_robo, ordens):
    """Verifica quais ordens são válidas com base nas peças disponíveis."""
    ordens_validas_robo = {peca['id'] for peca in pecas_robo}
    ordens_validas = [ordem for ordem in ordens if ordem['A'] in ordens_validas_robo]
    return ordens_validas

def distribuir_ordens(ordens, pecas_robo):
    hoje = datetime.now()
    ordens_nao_alocados = []

    # Agrupa ordens semelhantes pelo prefixo de 8 dígitos do ID
    grupos_semejantes = {}
    for ordem in ordens:
        chave_grupo = ordem['A'][:7]  # Considera os 7 primeiros dígitos do ID
        if chave_grupo not in grupos_semejantes:
            grupos_semejantes[chave_grupo] = []
        grupos_semejantes[chave_grupo].append(ordem)

    # Ordena grupos de ordens por prioridade
    grupos_ordenados = sorted(
        grupos_semejantes.values(),
        key=lambda g: (g[0]['A'] not in ordens_ESPECIFICOS, g[0]['D'] > hoje),
        reverse=False
    )

    # Define robôs disponíveis
    robos_dedicados = {'ROBO_DEMO_01', 'ROBO_DEMO_09', 'ROBO_DEMO_02', 'ROBO_DEMO_05'}
    robos_gerais = [nome for nome in ROBOS_NOMES if nome not in robos_dedicados and nome not in ROBO_INATIVO]

    robos = {nome: [] for nome in ROBOS_NOMES}
    tempos_robos = {nome: 0 for nome in ROBOS_NOMES}

    # Mapeia qual grupo de ordens já foi alocado em qual robô
    grupo_para_robo = {}

    def alocar_ordem(ordem, robo):
        quantidade_restante = ordem['C']
        tempo_por_unidade = next((p['tempo'] for p in pecas_robo if p['id'] == ordem['A']), None)

        if quantidade_restante == 0 or tempo_por_unidade is None:
            ordens_nao_alocados.append(ordem)
            return False

        tempo_disponivel = TEMPO_TRABALHO_DIARIO - tempos_robos[robo]
        unidades_possiveis = min(quantidade_restante, tempo_disponivel // tempo_por_unidade)
        tempo_parcial = unidades_possiveis * tempo_por_unidade

        if unidades_possiveis > 0:
            robos[robo].append({
                'id': ordem['A'],
                'quantidade': unidades_possiveis,
                'data': ordem['D'],
                'descricao': ordem['B'],
                'tempo_total': tempo_parcial
            })
            tempos_robos[robo] += tempo_parcial
            quantidade_restante -= unidades_possiveis

        if quantidade_restante > 0:
            ordens_nao_alocados.append({'A': ordem['A'], 'C': quantidade_restante, 'D': ordem['D'], 'B': ordem['B']})

        return True

    # Alocar ordens grupo por grupo
    for grupo in grupos_ordenados:
        chave_grupo = grupo[0]['A'][:8]

        # Verifica se esse grupo já foi alocado em um robô específico
        if chave_grupo in grupo_para_robo:
            robo_alocado = grupo_para_robo[chave_grupo]
        else:
            # Define um robô adequado para o grupo
            if grupo[0]['A'] in ordens_ESPECIFICOS:
                robo_alocado = ordens_ESPECIFICOS[grupo[0]['A']]
                if robo_alocado in ROBO_INATIVO:
                    ordens_nao_alocados.extend(grupo)
                    continue
            else:
                robo_alocado = min(robos_gerais, key=lambda r: tempos_robos[r])

            grupo_para_robo[chave_grupo] = robo_alocado  # Salva o robô escolhido para este grupo

        # Alocar todas as ordens do grupo no mesmo robô
        for ordem in grupo:
            alocar_ordem(ordem, robo_alocado)

    tempos_ociosos = {nome: TEMPO_TRABALHO_DIARIO - tempo for nome, tempo in tempos_robos.items()}
    return robos, ordens_nao_alocados, tempos_robos, tempos_ociosos

def gerar_grafico(tempos_robos, tempos_ociosos, caminho_arquivo):
    """Gera um gráfico único mostrando o tempo trabalhado e ocioso dos robôs em colunas empilhadas."""
    nomes_robos = list(tempos_robos.keys())
    tempos_robos_values = [tempos_robos[nome] for nome in nomes_robos]
    tempos_ociosos_values = [tempos_ociosos[nome] for nome in nomes_robos]

    fig, ax = plt.subplots(figsize=(14, 7))

    bar_width = 0.6
    index = range(len(nomes_robos))

    # Empilhar os tempos trabalhado e ocioso com cores mais visíveis
    bars1 = ax.bar(index, tempos_robos_values, bar_width, label='Tempo Trabalhado', color='#1f77b4')  # Azul escuro
    bars2 = ax.bar(index, tempos_ociosos_values, bar_width, bottom=tempos_robos_values, label='Tempo Ocioso', color='#ff7f0e')  # Laranja

    ax.set_xlabel('Robôs', fontsize=12, fontweight='bold')
    ax.set_ylabel('Tempo (min)', fontsize=12, fontweight='bold')
    ax.set_title('Tempo Trabalhado e Ocioso dos Robôs', fontsize=14, fontweight='bold')
    ax.set_xticks(index)
    ax.set_xticklabels(nomes_robos, rotation=45, ha='right', fontsize=10)
    ax.legend()

    plt.tight_layout()
    plt.savefig(caminho_arquivo)
    plt.close()

def is_atrasado(data_ordem, data_futura):
    """Verifica se a data da ordem é considerada atrasada em relação à data futura."""
    if isinstance(data_ordem, datetime):
        data_ordem = data_ordem.date()
    if isinstance(data_futura, datetime):
        data_futura = data_futura.date()
    
    return data_ordem < data_futura

class PDF(FPDF):
    def header(self):
        self.set_font("Arial", 'B', 14)
        
        data_hoje = datetime.now().strftime("%d/%m/%Y")
        texto = f"Distribuição de Ordens para Robôs ({data_hoje})"
        self.cell(0, 10, texto, 0, 1, 'C')
        
        self.set_draw_color(0, 0, 0)
        y = self.get_y()
        self.line(self.l_margin, y, self.w - self.r_margin, y)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

def criar_relatorio_pdf(robos, ordens_nao_alocados, pecas_robo, ordens_validos, comprimento_ordens, data_futura, caminho_arquivo):
    """Cria um relatório em PDF com os detalhes dos robôs e ordens não alocados, incluindo o gráfico gerado e uma tabela de resultados."""
    pdf = PDF()
    pdf.set_font("Arial", size=12)

    hoje = datetime.now().date()

    for robo, ordens in robos.items():
        pdf.add_page()
        pdf.set_font("Arial", 'B', size=12)
        pdf.cell(0, 10, txt=f"Ordens Alocadas:", ln=True)
        pdf.set_font("Arial", size=12)
        
        pdf.set_font("Arial", 'B', size=14)
        pdf.set_text_color(0, 0, 255)
        pdf.cell(0, 10, txt=f"{robo}:", ln=True)
        pdf.set_font("Arial", size=12)
        pdf.set_text_color(0, 0, 0)
        pdf.set_fill_color(200, 220, 255)
        pdf.cell(0, 10, txt=f"Tempo Total de Fabricação: {minutos_para_hms(sum(ordem['tempo_total'] for ordem in ordens if ordem['quantidade'] > 0))}", ln=True, fill=True)
        
        for ordem in ordens:
            if ordem['quantidade'] > 0:
                if is_atrasado(ordem['data'].date(), data_futura):
                    pdf.set_font("Arial", 'I', 12)
                    pdf.set_text_color(255, 0, 0)
                else:
                    pdf.set_font("Arial", size=12)
                    pdf.set_text_color(0, 0, 0)
                
                pdf.cell(0, 10, txt=f"{ordem['id']} - ({ordem['descricao']}) - {ordem['quantidade']} unidades ({minutos_para_hms(ordem['tempo_total'])})", ln=True)
                pdf.cell(0, 10, txt=f"Data Planejada: {ordem['data'].strftime('%d/%m/%Y')}", ln=True)
                pdf.set_text_color(0, 0, 0)
    
    pdf.add_page()
    pdf.set_font("Arial", 'B', size=12)
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(0, 10, txt="Ordens não Alocadas:", ln=True)

    for ordem in ordens_nao_alocados:
        tempo_total_ordem = ordem['C'] * next(p['tempo'] for p in pecas_robo if p['id'] == ordem['A'])
        if is_atrasado(ordem['D'].date(), data_futura):
            pdf.set_font("Arial", 'I', 12)
            pdf.set_text_color(255, 0, 0)
        else:
            pdf.set_font("Arial", size=12)
            pdf.set_text_color(0, 0, 0)
        
        pdf.cell(0, 10, txt=f"{ordem['A']} - ({ordem['B']}) - {ordem['C']} unidades ({minutos_para_hms(tempo_total_ordem)})", ln=True)
        pdf.cell(0, 10, txt=f"Data Planejada: {ordem['D'].strftime('%d/%m/%Y')}", ln=True)
        pdf.set_text_color(0, 0, 0)

    pdf.add_page()

    pdf.set_font("Arial", size=12)
    total_robos = len(ROBOS_NOMES)
    total_ordens_robo = len(ordens_validos)
    total_unidades = sum(ordem['C'] for ordem in ordens_validos)
    unidades_alocadas = sum(ordem['quantidade'] for ordens in robos.values() for ordem in ordens if ordem['quantidade'] > 0)
    total_ordens_nao_alocadas = len(ordens_nao_alocados)
    total_unidades_nao_alocadas = sum(ordem['C'] for ordem in ordens_nao_alocados)
    ordens_atrasadas = sum(1 for ordem in ordens_validos if is_atrasado(ordem['D'].date(), data_futura))
    porcentagem_ordens_robo = (total_ordens_robo / (comprimento_ordens - 2)) * 100
    porcentagem_formatada = "{:.2f}".format(porcentagem_ordens_robo)
    
    pdf.set_font("Arial", 'B', size=12)
    pdf.cell(0, 10, txt="Resumo dos Resultados:", ln=True)
    pdf.set_font("Arial", size=12)
    
    pdf.cell(0, 10, txt=f"Total de Ordens do Peças e Componentes: {comprimento_ordens - 1}", ln=True)
    pdf.cell(0, 10, txt=f"Total de Ordens do Robô: {total_ordens_robo} ({porcentagem_formatada}%)", ln=True)
    pdf.cell(0, 10, txt=f"Ordens não Alocadas no Robô: {total_ordens_nao_alocadas}", ln=True)
    pdf.cell(0, 10, txt=f"Total de Unidades do Robô: {total_unidades}", ln=True)
    pdf.cell(0, 10, txt=f"Unidades Alocadas no Robô: {unidades_alocadas}", ln=True)
    pdf.cell(0, 10, txt=f"Unidades não Alocadas no Robô: {total_unidades_nao_alocadas}", ln=True)
    pdf.cell(0, 10, txt=f"Ordens Atrasadas: {ordens_atrasadas}", ln=True)
    pdf.cell(0, 10, txt=f"Robôs Disponíveis: {total_robos - len(ROBO_INATIVO)}", ln=True)
    pdf.cell(0, 10, txt=f"Robôs Quebrados: {len(ROBO_INATIVO)}", ln=True)
    
    if os.path.exists(caminho_arquivo):
        pdf.ln(10)
        pdf.image(caminho_arquivo, x=10, y=None, w=180)

    data_hoje = datetime.now().strftime('%d_%m_%Y')
    pdf_path = os.path.join(PASTA_DADOS, f'Pecas_e_Componentes_Relatorio_Ordens_{data_hoje}.pdf')
    pdf.output(pdf_path)
    print(f"Relatório gerado com sucesso em: {pdf_path}")
    input("Pressione Enter para sair...")

def main():
    pecas_robo = carregar_pecas_robo(CAMINHO_CSV)
    caminho_ods, data_futura = obter_nome_arquivo_ods()
    ordens, comprimento_ordens = ler_ordens_do_ods(caminho_ods)
    ordens_validos = verificar_ordens(pecas_robo, ordens)
    robos, ordens_nao_alocados, tempos_robos, tempos_ociosos = distribuir_ordens(ordens_validos, pecas_robo)
    
    # Definir data de hoje e caminho do arquivo gráfico
    data_hoje = datetime.now().strftime('%d_%m_%Y')
    
    caminho_arquivo = os.path.join(PASTA_DADOS, f'Tempo_Robos_{data_hoje}.png')
    gerar_grafico(tempos_robos, tempos_ociosos, caminho_arquivo)
    criar_relatorio_pdf(robos, ordens_nao_alocados, pecas_robo, ordens_validos, comprimento_ordens, data_futura, caminho_arquivo)

if __name__ == "__main__":
    main()
