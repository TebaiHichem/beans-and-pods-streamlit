import streamlit as st
from pandas import read_csv
import pandas as pd
import numpy as np
import seaborn as sns
from pandas.plotting import scatter_matrix
from matplotlib import pyplot as plt
import io

st.set_page_config(page_title="Beans and Pods", page_icon="☕", layout="wide")

st.sidebar.title("Beans and Pods")
st.sidebar.markdown("---")
st.sidebar.success("Projet Streamlit")
st.sidebar.markdown("---")

menu=st.sidebar.selectbox("Navigation",['Accueil','Chargement et qualité des données','Aperçu des données','Les corrélations','Visualisation','Rapport'])

try:
    chemin='BeansDataSet.csv'
    data=read_csv(chemin)
    index=[f'Transaction_{i}' for i in range(1,len(data)+1)]
    data.index=index
except:
    st.write('Erreur de Lecture')

st.markdown(
    """
    <div style='text-align:center; background-color:#f5efe6; padding:20px; border-radius:10px;'>
    <h1 style='color:#6f4e37;'>☕ Analyse des ventes - Beans and Pods</h1>
    <p style='color:#4b3832; font-size:18px;'>Application Streamlit pour explorer les données de ventes et proposer des recommandations marketing</p>
    </div>
    """,unsafe_allow_html=True
)

st.markdown("---")

if menu=='Accueil':

    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Affichage des données</h2>
        </div>
        """,unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Nombre de lignes", data.shape[0])
    col2.metric("Nombre de colonnes", data.shape[1])
    col3.metric("Valeurs manquantes", data.isnull().sum().sum())

    st.markdown("---")
    st.dataframe(data, use_container_width=True)

elif menu=='Chargement et qualité des données':
    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Chargement et qualité des données</h2>
        </div>
        """,unsafe_allow_html=True
    )

    st.subheader('Informations sur le dataset')
    buffer = io.StringIO()
    data.info(buf=buffer)
    s = buffer.getvalue()
    st.text(s)

    st.markdown("---")

    st.subheader('Valeurs manquantes ?')
    st.write(data.isnull().any())

    st.markdown("---")

    st.subheader('Total par descripteur')
    st.write(data.isnull().sum())

    st.markdown("---")

    st.subheader('Total des valeurs manquantes')
    st.write(data.isnull().sum().sum())

    d1=data.fillna(0)

    st.markdown("---")

    st.subheader('Données après remplacement des valeurs manquantes par 0')
    st.dataframe(d1, use_container_width=True)

    st.markdown("---")

    st.subheader('Total des valeurs manquantes après traitement')
    st.write(d1.isnull().sum().sum())

    st.markdown("---")

    st.subheader('Heatmap des valeurs manquantes')
    figure,ax=plt.subplots(figsize=(15,8))
    sns.heatmap(data.isnull().head(15),cmap='plasma',annot=True,ax=ax)
    st.pyplot(figure)

elif menu=='Aperçu des données':
    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Aperçu des données</h2>
        </div>
        """,unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Lignes", data.shape[0])
    col2.metric("Colonnes", data.shape[1])
    col3.metric("Valeurs manquantes", data.isnull().sum().sum())

    st.markdown("---")

    st.subheader('Affichage des 10 premières transactions :')
    st.dataframe(data.head(10), use_container_width=True)

    st.markdown("---")

    st.subheader('Affichage des 10 dernières transactions :')
    st.dataframe(data.tail(10), use_container_width=True)

    st.markdown("---")

    st.subheader('Les types des données :')
    st.write(data.dtypes)

    st.markdown("---")

    st.subheader('Les dimensions:')
    st.write(f'Nombre de lignes : {data.shape[0]}')
    st.write(f'Nombre de colonnes : {data.shape[1]}')

    st.markdown("---")

    st.subheader('distribution de Channel')
    channel_count=data.groupby('Channel').size()
    st.write(channel_count)
    
    figure,ax=plt.subplots()
    data['Channel'].value_counts().plot(kind='bar',color=['#6f4e37','#c4a484'],ax=ax)
    ax.set_xlabel('Channel')
    ax.set_ylabel('Nombre de transactions')
    st.pyplot(figure)

    figure,ax=plt.subplots()
    data['Channel'].value_counts().plot(kind='pie',autopct='%1.1f%%',ax=ax)
    ax.set_ylabel('')
    st.pyplot(figure)

    st.markdown("---")

    st.subheader('distribution de Region')
    region_count=data.groupby('Region').size()
    st.write(region_count)
    
    figure,ax=plt.subplots()
    data['Region'].value_counts().plot(kind='bar',color=['#6f4e37','#a67c52','#d2b48c'],ax=ax)
    ax.set_xlabel('Region')
    ax.set_ylabel('Nombre de transactions')
    st.pyplot(figure)

    figure,ax=plt.subplots()
    data['Region'].value_counts().plot(kind='pie',autopct='%1.1f%%',ax=ax)
    ax.set_ylabel('')
    st.pyplot(figure)

    st.markdown("---")

    st.subheader('Statistiques descriptives :')
    st.write(data.describe())

elif menu=='Les corrélations':
    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Etude de corrélation</h2>
        </div>
        """,unsafe_allow_html=True
    )

    figure,ax=plt.subplots(figsize=(15,15))    
    sns.heatmap(data.corr(numeric_only=True),annot=True,cmap='coolwarm',fmt='.3f',ax=ax)
    st.pyplot(figure)

elif menu=='Visualisation':
    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Les techniques de visualisation</h2>
        </div>
        """,unsafe_allow_html=True
    )

    st.subheader('Les Histogrammes')
    data.hist(bins=25,figsize=(15,10),grid=True)
    st.pyplot(plt.gcf())

    st.markdown("---")

    st.subheader('Histogramme pour Arabica')
    figure,ax=plt.subplots(figsize=(10,10))
    ax.hist(data['Arabica'],bins=20)
    ax.set_xlabel('Valeurs Arabica')
    ax.set_ylabel('Fréquence')    
    st.pyplot(figure)

    st.markdown("---")

    st.subheader('Les graphes de densité')
    data.plot(kind='density',subplots=True,figsize=(15,15),sharex=False,sharey=False)
    st.pyplot(plt.gcf())

    st.markdown("---")

    st.subheader('Les boites à Moustaches')
    data.plot(kind='box',subplots=True,figsize=(15,15))
    st.pyplot(plt.gcf())

    st.markdown("---")

    st.subheader('Scatter Matrices')
    scatter_matrix(data,figsize=(15,15),c='g')
    st.pyplot(plt.gcf())

else:
    st.markdown(
        """
        <div style='background-color:#ede0d4; padding:10px; border-radius:8px;'>
        <h2 style='color:#6f4e37;'>Rapport d'analyse</h2>
        </div>
        """,unsafe_allow_html=True
    )

    st.subheader('Analyses : ')
    st.write("- Analyse des ventes selon le canal")
    st.write("- Analyse des ventes selon la région")
    st.write("- Analyse des produits les plus vendus")
    st.write("- Étude des corrélations entre les produits")

    st.markdown("---")

    st.subheader('Conclusions : ')
    st.write("- Cibler le canal le plus performant")
    st.write("- Mettre en avant les produits les plus vendus")
    st.write("- Prioriser les régions les plus rentables")
    st.write("- Collecter plus de données à l’avenir")

    st.markdown("---")

    st.subheader('Données supplémentaires à collecter : ')
    st.write("- Date de la vente")
    st.write("- Prix unitaire")
    st.write("- Montant total")
    st.write("- Informations client")
    st.write("- Promotions appliquées")