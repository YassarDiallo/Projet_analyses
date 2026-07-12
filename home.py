import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns 

df=pd.read_csv('student_placement_career_success_dataset.csv')
# print(f"Affiche les 5 premieres \n {df.head()}")
# print(f"Affiche les 5 dernières lignes \n {df.tail()}")
# print(f"Affiche le nombre total des lignes et des colonnes \n {df.shape} ")
# print(f"Le nombre des lignes est \n {df.shape[0]}")
# print(f"Le nombre des colonnes est \n {df.shape[1]}")
# print(f"La liste des colonnes est \n {df.columns.tolist()}")
# liste=list(df)
# print(f"Après transformation de la liste des colonnes en une liste de python classique est \n {type(liste)}")
# print(f"Les informations générales du dataset est \n {df.to_string()}")
# print(f"Les noms des colonnes sont \n {df.columns}")
# print(f"Les valeurs non nuls sont \n {df.isna().sum()}")
# colonnes_manquantes=df.isna().sum()
# print(f"Les noms des colonnes contenants des valeurs nulles sont \n {colonnes_manquantes[colonnes_manquantes>0]}")
# print(f"Les types des données sont \n {df.describe().transpose()}")

# Partie 3
# colonne_numerique=df.select_dtypes(include='number')
# colonne_textuelle=df.select_dtypes(include='object')
# print(f"Le resumé statistique des colonnes numeriques est \n {colonne_numerique}")
# print(f"Le resumé statistique des colonnes textuelles est \n {colonne_textuelle}")
# print(f"La moyenne de la colonne age est \n {df['age'].mean()}")
# print(f"L'age minimum est \t {df['age'].min()} ")
# print(f"L'age maximum est \t {df['age'].max()} ")
# print(f"La moyenne de la colonne cgpa est {df['cgpa'].mean()}")
# print(f"La moyenne de la colonne attendance_percentage est {df['attendance_percentage'].mean()}")
# print(f"Affiche le minimum et le maximum des salaires \t {df['salary_lpa'].min()}  et  le Maximum est {df['salary_lpa'].max()}")
# print(f"Affiche la mediane du salaire est \n {df['salary_lpa'].median()}")

# Partie 4 
# print(f"Verification de detention des valeurs manquantes \n {df.isna().sum()}")
valeur_manquantes=df.isna().sum()
# print(f"Le nombre des valeurs manquantes dans chaques colonnes est \t {df.value_counts(df.isna().sum())}")
# print(f"Verification des valeurs manquantes est \t {df.isna().any()}")
