import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


# Importar datos
df = pd.read_csv('medical_examination.csv')


# Crear columna overweight
df['overweight'] = (
    df['weight'] / ((df['height'] / 100) ** 2) > 25
).astype(int)


# Normalizar colesterol y glucosa
df['cholesterol'] = df['cholesterol'].apply(
    lambda x: 0 if x == 1 else 1
)

df['gluc'] = df['gluc'].apply(
    lambda x: 0 if x == 1 else 1
)


# Función gráfico categórico
def draw_cat_plot():

    # Preparar datos
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=[
            'active',
            'alco',
            'cholesterol',
            'gluc',
            'overweight',
            'smoke'
        ]
    )

    # Agrupar y contar
    df_cat = (
        df_cat
        .groupby(['cardio', 'variable', 'value'])
        .size()
        .reset_index(name='total')
    )

    # Crear gráfico
    fig = sns.catplot(
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        data=df_cat,
        kind='bar'
    ).fig

    return fig


# Función mapa de calor
def draw_heat_map():

    # Limpiar datos
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # Correlación
    corr = df_heat.corr()

    # Máscara
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Configurar figura
    fig, ax = plt.subplots(figsize=(12, 10))

    # Heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        square=True,
        linewidths=.5,
        cbar_kws={'shrink': .5},
        ax=ax
    )

    return fig