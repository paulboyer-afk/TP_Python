import pandas as pd
import numpy as np
import datetime
import matplotlib.pyplot as plt
import cartopy
import cartopy.crs as ccrs



"""
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.max_colwidth", None)
pd.set_option("display.width", None)"""
"""
# Création d'une Series avec un index explicite
""""""s = pd.Series([10, 20, 30, 40, 50], index=["a", "b", "c", "d", "e"])
print(s)
print("Index de la série :", s.index)
print("Valeurs de la série :", s.values)"""

"""

# Accès aux éléments
print("Élément d'indice 0, comme un tableau numpy :", s.iloc[0])
print("Élément 'a' :", s['a'])
print("Éléments 'a' à 'c' :", s.loc['a':'c'])
"""
def dataframe1():
    d = {
        "Classe": pd.Series(["O2","O6", "B0"], index=[0, 1, 2]),
        "Rayon (R/R☉)": pd.Series([12, 9.8, 7.4], index=[1, 2, 3]),
        "Masse (M/M☉)": pd.Series([100, 35, 18], index=[0, 1, 2]),
        "Luminosité (L/L☉)": pd.Series([800.000, 	180.000, 20.000], index=[1, 2, 3]),
        "Température (K)": pd.Series([50.000, 38.000, 30.000], index=[0, 1, 2]),
        "Etoile": pd.Series(["BI 253", "Theta Orionis C", "Phi Orionis"], index=[1, 2, 3]),
    }
    df = pd.DataFrame(d)


    # Afficher la dataframe
    print("DataFrame :")
    print(df)   
    print("\n") 

    # Afficher les premières lignes
    print("Premières lignes :")
    print(df.head(2))
    print("\n")

    # Informations sur la structure
    print("Informations sur la DataFrame :")
    df.info()
    print("\n")

    # Types des colonnes
    print("Types des colonnes :")
    print(df.dtypes)
    print("\n")

    # Statistiques descriptives
    print("Statistiques descriptives :")
    print(df.describe())
    print("\n")

    # Noms des colonnes
    print(f"Nom des colonnes : {df.columns.tolist()}\n")

    # Nombre de lignes et colonnes
    print(f"Dimensions : {df.shape[0]} lignes, {df.shape[1]} colonnes\n")    
    return 


def conversion_type () :
   

    df = pd.DataFrame({
        "station": ["Station A", "Station B", "Station B", "Station D"],
        "temperature": [15.5, 18.2, 16.8, 17.3],
        "precipitation": [2.5, 0.0, 1.2, np.nan],
        "date": ["2024-01-15", "2024-01-16", "2024-01-17", "2024-01-18"],
        "qualite": ["bon", "moyen", "bon", "excellent"]
    })

    print("Types avant conversion :")
    print(df.dtypes)
    print()

    # Conversion de la colonne 'station' en type category
    df['station'] = df['station'].astype('category')

    # Conversion de la colonne 'qualite' en type category 
    df['qualite'] = df['qualite'].astype('category')

    # Conversion de la colonne 'date' en datetime
    df['date'] = pd.to_datetime(df['date'])

    print("Types après conversion :")
    print(df.dtypes)
    print()

    # Pour les colonnes catégorielles, on peut accéder aux catégories
    print("Catégories de 'qualite' :", df['qualite'].cat.categories.tolist())

    # Les statistiques descriptives changent !
    print("Statistiques sur les catégories :")
    print(df.describe(include='category'))

    print("Statistiques sur les dates :")
    print(df[['date']].describe())
    return

def sel_col_lig():
    df = pd.DataFrame({
    "station": ["A", "B", "C", "D", "E"],
    "temperature": [15.5, 18.2, 16.8, 17.3, 14.9],
    "precipitation": [2.5, 0.0, 1.2, 3.8, 5.1],
    })

    # Sélectionner une colonne (retourne une Series)
    print("Colonne 'temperature' :")
    print(df['temperature'])
    print(type(df['temperature']))
    print()

    # Sélectionner plusieurs colonnes (retourne une DataFrame)
    print("Colonnes 'station' et 'temperature' :")
    print(df[['station', 'temperature']])
    print()

    # Sélectionner des lignes par position avec iloc
    # avec la possibilité de slicer
    print("Lignes 1 à 3 (position) :")
    print(df.iloc[1:4])
    print()

    # Filtrer les lignes selon une condition
    print("Stations avec température > 16 :")
    print(df[df['temperature'] > 16])
    print()

    # Filtrer avec plusieurs conditions
    print("Stations avec température > 16 ET precipitation < 2 :")
    print(df[(df['temperature'] > 16) & (df['precipitation'] < 2)][['station']])
    return


def chang_index_dataframe():
        
    df = pd.DataFrame({
        "code_station": ["A01", "B02", "A01", "C03", "B02"],
        "date": ["2024-01-15", "2024-01-15", "2024-01-16", "2024-01-15", "2024-01-16"],
        "debit": [10.5, 8.2, 11.3, 15.4, 7.9]
    })

    print("DataFrame originale :")
    print(df)
    print()

    # Changer l'index pour utiliser code_station
    df_indexed = df.set_index('code_station')
    print("Après set_index('code_station') :")
    print(df_indexed)
    print()

    # Accéder à toutes les données de la station A01
    print("Toutes les observations de la station A01 :")
    print(df_indexed.loc['A01'])
    print()

    # Revenir à l'index numérique par défaut
    df_reset = df_indexed.reset_index()
    print("Après reset_index() :")
    print(df_reset)

    return

def manip_struct_df():
    df = pd.DataFrame({
    "station": ["A", "B", "C"],
    "temperature": [15.5, 18.2, 16.8],
    "precipitation": [2.5, 0.0, 1.2]
    })

    print("DataFrame initiale :")
    print(df)
    print()

    # Ajouter une nouvelle colonne
    df['humidite'] = [65, 70, 68]
    print("Après ajout de la colonne 'humidite' :")
    print(df)
    print()

    # Ajouter une colonne calculée
    df['t_fahrenheit'] = df['temperature'] * 9/5 + 32
    print("Après ajout de la température en Fahrenheit :")
    print(df)
    print()

    # Supprimer une colonne
    df_sans_f = df.drop('t_fahrenheit', axis=1)
    print("Après suppression de 't_fahrenheit' (axis=1 pour colonnes) :")
    print(df_sans_f)
    print()

    # Supprimer des lignes (par index)
    df_sans_ligne = df.drop(1, axis=0)
    print("Après suppression de la ligne d'index 1 (axis=0 pour lignes) :")
    print(df_sans_ligne)
    return

def trait_donne_num() :

    df = pd.DataFrame({
        "station": ["A", "B", "C", "D", "E"],
        "temperature": [15.5, np.nan, 16.8, 17.3, np.nan],
        "precipitation": [2.5, 0.0, np.nan, 3.8, 5.1]
    })

    print("DataFrame avec valeurs manquantes :")
    print(df)
    print()

    # Détecter les valeurs manquantes
    print("Valeurs manquantes (True = manquant) :")
    print(df.isna())
    print()

    # Compter les valeurs manquantes par colonne
    print("Nombre de valeurs manquantes par colonne :")
    print(df.isna().sum())
    print()

    # Supprimer les lignes avec des valeurs manquantes
    df_sans_na = df.dropna()
    print("Après dropna() (suppression des lignes avec NaN) :")
    print(df_sans_na)
    print()

    # Remplir les valeurs manquantes
    df_filled = df.fillna(0)
    print("Après fillna(0) (remplacement des NaN par 0) :")
    print(df_filled)
    print()

    # Remplir avec la moyenne de la colonne
    df_mean = df.copy()
    df_mean['temperature'] = df_mean['temperature'].fillna(df_mean['temperature'].mean())
    print("Après remplacement des NaN de température par la moyenne :")
    print(df_mean)

    return 

def valeur_manquantes():

    df = pd.DataFrame({
        "region": ["Grand-Est", "Grand-Est", "Nouvelle-Aquitaine", 
                "Nouvelle-Aquitaine", "Grand-Est"],
        "station": ["A", "B", "C", "D", "E"],
        "temperature": [15.5, 18.2, 20.1, 19.5, 16.3],
        "precipitation": [2.5, 0.0, 1.2, 3.8, 5.1]
    })

    print("DataFrame :")
    print(df)
    print()

    # Grouper par région et calculer la moyenne des températures
    grouped = df.groupby('region')
    print("Moyennes par région :")
    print(grouped[["temperature", "precipitation"]].mean())
    print()

    # Compter le nombre de stations par région
    print("Nombre de stations par région :")
    print(grouped.size())
    print()

    # Appliquer plusieurs fonctions d'agrégation
    print("Statistiques détaillées par région :")
    print(grouped['temperature'].agg(['mean', 'min', 'max', 'std']))

    return


def pivot_de_table():

    df = pd.DataFrame(
    {
        "pièce": ["chambre", "salon", "cuisine"] * 6,
        "température": [20, 22, 21, 21, 23, 22, 19, 21, 20, 22, 24, 23, 20, 22, 21, 21, 23, 22],
        "date": [datetime.datetime(2025, 7, 25)]*3 + [datetime.datetime(2025, 7, 26)]*3 + [datetime.datetime(2025, 7, 27)]*3 + 
                [datetime.datetime(2025, 7, 28)]*3 + [datetime.datetime(2025, 7, 29)]*3 + [datetime.datetime(2025, 7, 30)]*3,
    }
    )
    print(df)

    pivoted = pd.pivot_table(df, values="température", index=["date"], columns=["pièce"])
    print(pivoted)

    print(pivoted["chambre"])
    pivoted.plot(title="Température de la chambre au fil du temps")
    plt.xlabel("Date")
    plt.ylabel("Température (°C)")
    plt.show()
    return 


def seq_principale():

    df = pd.read_csv("hipparcos.csv", sep=";", comment="#", )
    

    # Magnitude Absolue

    df['Plx']= pd.to_numeric(df['Plx'], errors="coerce")
    df['Vmag']= pd.to_numeric(df['Vmag'], errors="coerce")
    df['B-V']= pd.to_numeric(df['B-V'], errors="coerce")
    df['magnitude_absolue'] = df['Vmag'] + 5*np.log(df['Plx']/1000)

    # Luminosité

    df['Luminosité'] = 10**((4.83-df['magnitude_absolue'])/2.5)

    # df_pivoted = pd.pivot_table(df, values="Luminosité", index=["B-V"], columns=["Luminosité"]) non
    ax1 = df.plot.scatter(x='B-V', y='Luminosité', alpha=0.2)
    plt.yscale("log")
    plt.xlabel("couleur B-V")
    plt.ylabel('Luminosité Relative')
    plt.title("Diagramme de Hertzsprung-Russel")
    
    plt.show()
    print(df)
    return 

def read_dat(filepath: str):

    df = pd.read_csv(filepath, header=0, sep=";")

    return df 

def nombre_lignes():

    df = read_dat("ecoulements.csv")

    num_lignes = df.shape[0]
    print(f"La dataframe pandas contient {num_lignes} lignes")

    return 

def fix_datatypes(df):

    
    print(df.describe())
    #les données mis en avant (moyenne, mn , mediane...)sne sont pas pertinenetes sur les communes
    print(df['date_observation'])


    for nom in df.columns.tolist():
        if "code" in nom :
            df[nom] = df[nom].astype('category')
        elif "libelle" in nom :
            df[nom] = df[nom].astype('string[python]')
        elif "uri" in nom :
            df[nom] = df[nom].astype('string[python]')
        elif "date" in nom :
            df[nom] = pd.to_datetime(df[nom])
    #print(df.dtypes)

    df_described=df.describe(include='category')
    #les données mis en avant (nombre, unicité..)sont davanatges pertinenetes sur les communes
    print(df['date_observation'])
    #changement du type de la date, étendue temporelle de 5 mois
    print(df_described)
    # 1 code région unique
    # 37 code commune unique
    # code ecoulement le plus fréquent 1a

    print(df.loc[20])
    # 20 eme données sur FREMONVILLE
    print(df.iloc[1])
    #print(df.loc[3])
    #print(df.iloc[3])

    # on index par rapport au code station
    df_index = df.set_index('code_station')

    # on vient chercher la datfrmae de toute les lignes avec ce code sattion
    subdf = df_index.loc["B2030001"]
    print(f"La dataframe de tout les code station B2030001 est {subdf}")
    

    subdf = df_index.loc["B2030001"].reset_index()

    index=df['code_ecoulement'].cat.categories
    print(f"les valeurs catégorielles que peut prendre la colonne 'code_ecoulement'sont {index}")
    

    df_set_index_ecoul = df.set_index('code_ecoulement')
    subdf_ecoul= df_set_index_ecoul.loc["1f"]
    nb_observations = subdf_ecoul.count()
    subdf_ecoul_described= df_set_index_ecoul.loc["1f"].describe(include='category')
    subdf_ecoul_described_top= df_set_index_ecoul.loc["1f"].describe(include='category').loc["top"]
    subdf_ecoul_described_top_code_station= df_set_index_ecoul.loc["1f"].describe(include='category').loc["top"].loc["code_station"]

    print(f"la datframe des code ecoulement 1F est {subdf_ecoul}\n")
    print(f"le nombre d'observations ecoulement 1F est {nb_observations}\n")
    print(f"dataframe subdf_ecoul_described est \n{subdf_ecoul_described}\n")
    print(f"la ligne top de la dataframe est \n{subdf_ecoul_described_top}\n")
    print(f"le codde station est \n{subdf_ecoul_described_top_code_station}\n")



def supr_ajout_ligne(df):

    df_dropped_col=df.drop(["code_departement", 'libelle_departement', 'code_commune', 'libelle_commune', 'code_region', 'libelle_region', 'code_bassin', 'libelle_bassin', 'code_campagne', 'code_reseau', 'libelle_reseau', 'uri_reseau'], axis = 1)

    df_set_index =df.set_index('code_ecoulement')
    df_set_index_loc2 =  df_set_index.loc["2"]
    subdf_ecoul_described= df_set_index.loc["2"].describe(include='category')
    df_dropped_col_lig=df_set_index.drop(['2', '3'], axis = 0, inplace=True)

    print(f"DataFrame sans les colonnes indiquées {df_dropped_col}\n")
    print(f"DataFrame indexé par code écoulement  {df_set_index}\n")
    print(f"DataFrame sans les lignes indiquées loc 2 {df_set_index_loc2}\n")
    print(f"DataFrame sans les lignes indiquées loc 2 described {subdf_ecoul_described}\n")
    print(f"DataFrame sans les colonnes indiquées {df_dropped_col_lig}\n")
    return 


def localiser_données(df):

    # colonnes assoiées aux coordonnées d'observations sont la longitude et la latitude et les coordonnées x et y

    print(df['code_projection_station'].describe())
    #26
    print(df['libelle_projection_station'].describe())
    # RGF93 / Lambert 93
    # on retoruve bien le nom à la ligne 26...
    L_libelle_commune = df['libelle_commune'].tolist()
    df_index_libelle= df.set_index('libelle_commune')
    L_x=df_index_libelle['longitude'].tolist()
    L_y=df_index_libelle['latitude'].tolist()

    #print(f"la liste des libelle des commune {L_libelle_commune}")
    #print(f"la liste des libelle des coordonnées {L_x}")
                                                  


    plt.figure(figsize=(15, 15))
    crs = ccrs.epsg(9794) # RGF93/Lambert93 v2b
    # crs = ccrs.Mercator()

    # On définit un axe en spécifiant le système de projection que l'on souhaite utiliser
    ax = plt.axes(projection=crs) 

    # On ajoute quelques éléments graphiques fournit par cartopy
    ax.add_feature(cartopy.feature.LAND)
    ax.add_feature(cartopy.feature.BORDERS)
    ax.coastlines()

    # Show the longitude/latitude lines
    ax.gridlines(draw_labels=True)

    # On trace des points en spécifiant le système de projection dans lequel les coordonnées
    # sont définies. Matplotlib va les convertir dans la projection utilisée par l'axe
    commune_station = [
            {"lon": L_x[i], "lat": L_y[i], "name": L_libelle_commune[i]}
            for i in range(len(L_libelle_commune))
    ]

    
    ax.scatter([station["lon"] for station in commune_station],
            [station["lat"] for station in commune_station],
            color='blue', linewidth=2, marker='x',
            transform=ccrs.Geodetic(),
            )
    
    for station in commune_station:
        plt.text(station["lon"]+0.05, 
                station["lat"] , station["name"],
                horizontalalignment='left',
                transform=ccrs.Geodetic(),
                fontsize=5)
    
    plt.show()

    return 



if __name__ == "__main__":
    #nombre_lignes()
    #fix_datatypes(read_dat("ecoulements.csv"))
    #supr_ajout_ligne(read_dat("ecoulements.csv"))
    localiser_données(read_dat("ecoulements.csv"))
    #print(read_dat("ecoulements.csv"))