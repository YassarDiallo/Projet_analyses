import numpy as np
import pandas as pd
import matplotlib as plt
import seaborn as sns

df=pd.read_csv('student_placement_career_success_dataset.csv')

# print(f"Les 5 premières lignes sont \n {df.head()}")
# print(f"Les 5 dernières lignes sont \n {df.head()}")

# print(f"Le nombre des lignes et des colonnes sont `\n {df.shape}")
# print(f"Affichons la liste complete des colonnes \n {df.columns}")
# print(f"Affichons les informations génerales du dataset avec les types de données \n {df.info()}")
# print(f"Affichons le resumé statisque des colonnes numeriques \n {df.value_counts()}")
# print(f"Les colonnes contenants des valeurs manquantes sont \n {df.isna().sum()}")
# print(f"La colonne GitHub_repos contient : \n {df['GitHub_repos'].isna().sum()}")
# print(f"La colonne company_type contient : \n {df['company_type'].isna().sum()}")
# print(f"La colonne work_mode contient : \n {df['work_mode'].isna().sum()}")
# print(f"Les colonnes contenant des valeurs manquantes sont \n {df[['GitHub_repos','company_type','work_mode']].isna().sum()}")
# print(f"Verification de l'existance des lignes dupliquées \n {df.duplicated()}")
# print(f"Verification des nombres total des doublons \n {df.duplicated().sum()}")
# print(f"Verification de l'existance des doublons au niveau de student_id \n {df['student_id'].duplicated().sum()}")
colonnes_numeriques=df.select_dtypes(include=['number']).columns
colonnes_textuelles=df.select_dtypes(include=['object']).columns

# print(f"Les colonnes numeriques sont \n {colonnes_numeriques}")
# print(f"Les colonnes textuelles sont \n {colonnes_textuelles}")

print(f"Le nombre des valeurs differentes dans chaque colonne numerique est `\n {colonnes_numeriques.value_counts()}")
print(f"Le nombre des valeurs differentes dans chaque colonne  categorielle est `\n {colonnes_textuelles.value_counts()}")