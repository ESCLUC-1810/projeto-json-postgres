# %%
import pandas as pd
import psycopg2

# %%
caminho_do_arquivo = r"C:\Users\lucassantos\Desktop\Curso\Arquivo\01.+Postgree\01. Postgree\Origem de dados\V_OCORRENCIA_AMPLA.json"
df = pd.read_json(caminho_do_arquivo, encoding='utf-8-sig') # esse utf é que ele faz o python ignorar os pontos e traços

# %%
colunas = ["Numero_da_Ocorrencia","Classificacao_da_Ocorrência","Data_da_Ocorrencia","Municipio","UF","Regiao","Nome_do_Fabricante"]
df = df [colunas]
df.rename(columns= {"Classificacao_da_Ocorrência" : "Classificacao_da_Ocorrencia"  } ,inplace=True    )

# %%
# Parâmetros de conexão
dbname    = 'python'
user      = 'postgres'
password  = '123456'
host      = 'localhost'
port      = '5432'

# Criar uma conexão
conexao = psycopg2.connect(
    dbname=dbname,
    user=user,
    password=password,
    host=host,
    port=port
)

# Criar um cursor
cursor = conexao.cursor()
#Delete base antes da carga
cursor.execute(    " delete from public.anac    "                            )

#Carga de dados
# Loop para inserir os dados
for indice, coluna in df.iterrows():

    cursor.execute("""
        INSERT INTO Anac (
            Numero_da_Ocorrencia,
            Classificacao_da_Ocorrencia,
            Data_da_Ocorrencia,
            Municipio,
            UF,
            Regiao,
            Nome_do_Fabricante
        ) VALUES (%s,%s,%s,%s,%s,%s,%s)
    """, (
        coluna["Numero_da_Ocorrencia"],
        coluna["Classificacao_da_Ocorrencia"],
        coluna["Data_da_Ocorrencia"],
        coluna["Municipio"],
        coluna["UF"],
        coluna["Regiao"],
        coluna["Nome_do_Fabricante"],
    ))

# Salvar no banco
conexao.commit()

# Fechar conexões
cursor.close()
conexao.close()


