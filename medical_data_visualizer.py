import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Importa i dati dal file CSV
df = pd.read_csv('medical_examination.csv')

# 2. Aggiungi la colonna 'overweight' (sovrappeso)
# Formula BMI = peso (kg) / [altezza (m)]^2. Nota: l'altezza nel CSV è in cm, quindi va divisa per 100.
bmi = df['weight'] / ((df['height'] / 100) ** 2)
df['overweight'] = (bmi > 25).astype(int)

# 3. Normalizza i dati (0 = buono, 1 = male) per colesterolo e glucosio
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)

# 4. Funzione per disegnare il Categorical Plot
def draw_cat_plot():
    # 5. Crea un DataFrame per il cat plot usando pd.melt
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    # 6. Raggruppa e riformatta i dati per mostrare i conteggi (counts)
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
    
    # 7. Crea il grafico usando sns.catplot()
    g = sns.catplot(
        x='variable', 
        y='total', 
        hue='value', 
        col='cardio', 
        data=df_cat, 
        kind='bar'
    )

    # 8. Estrai la figura per l'output
    fig = g.fig

    # 9. Non modificare le linee successive
    fig.savefig('catplot.png')
    return fig

# 10. Funzione per disegnare la Heat Map
def draw_heat_map():
    # 11. Pulisci i dati filtrando i segmenti errati basati sui percentili richiesti
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 12. Calcola la matrice di correlazione
    corr = df_heat.corr()

    # 13. Genera una maschera per il triangolo superiore
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14. Configura la figura di matplotlib
    fig, ax = plt.subplots(figsize=(12, 12))

    # 15. Disegna la heatmap con sns.heatmap()
    sns.heatmap(
        corr, 
        mask=mask, 
        annot=True, 
        fmt=".1f", 
        cmap='coolwarm', 
        vmax=0.3, 
        center=0, 
        square=True, 
        linewidths=.5, 
        cbar_kws={"shrink": .5}
    )

    # 16. Non modificare le linee successive
    fig.savefig('heatmap.png')
    return fig