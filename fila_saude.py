import pandas as pd

df = pd.read_csv('triagem_machucados.csv', encoding='utf-8-sig')

mapeamento_cores = {
    'Leve': 'Verde',
    'Moderada': 'Amarelo',
    'Grave': 'Laranja',
    'Crítica': 'Roxo'
}
df['Cor da Pulseira'] = df['Gravidade do Machucado'].map(mapeamento_cores)
df['Cor da Pulseira'] = df['Cor da Pulseira'].fillna('Não classificado')

ordem_gravidade = ['Leve', 'Moderada', 'Grave', 'Crítica']

df['Gravidade do Machucado'] = pd.Categorical(
    df['Gravidade do Machucado'], 
    categories=ordem_gravidade, 
    ordered=True
)

df = df.sort_values(by='Gravidade do Machucado', ascending=True)

df.to_csv('triagem_com_pulseiras.csv', index=False, encoding='utf-8-sig')

print("Novo arquivo 'triagem_com_pulseiras.csv' gerado e ordenado por gravidade!")

print("\nVisualização dos dados (Ordenados de Leve a Crítica):")
print(df[['Nome', 'Gravidade do Machucado', 'Cor da Pulseira']])