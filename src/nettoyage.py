import numpy as np


def nettoyer(df):
    df = df.copy()
    df.columns = df.columns.str.strip()

    # 1. corriger les noms de classes (caractère bizarre)
    df["Label"] = df["Label"].astype(str).str.replace("\ufffd", "-", regex=False).str.strip()

    # 2. supprimer la colonne en double
    if "Fwd Header Length.1" in df.columns:
        df = df.drop(columns="Fwd Header Length.1")

    # 3. infinis -> manquants, puis supprimer ces lignes
    df = df.replace([np.inf, -np.inf], np.nan).dropna()

    # 4. supprimer les doublons
    df = df.drop_duplicates()

    # 5. supprimer les colonnes constantes
    constantes = [c for c in df.columns if c != "Label" and df[c].nunique() <= 1]
    df = df.drop(columns=constantes)

    return df