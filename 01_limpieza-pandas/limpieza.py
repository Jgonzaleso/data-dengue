import pandas as pd
from pathlib import Path

RAW   = Path("datos/raw")
CLEAN = Path("datos/limpio")
CLEAN.mkdir(parents=True, exist_ok=True)


def hoja1_defunciones():
    df = pd.read_excel(RAW / "BASE_CRUDA_DENGUE_2026.xlsx", sheet_name="1_defunciones_x_depto")
    df["letalidad"] = (df["defunciones_dengue"] / df["casos"] * 100).round(2)
    df = df[["geo", "casos", "poblacion", "defunciones_dengue", "letalidad"]].fillna(0)
    df.to_excel(CLEAN / "1_defunciones_x_depto.xlsx", index=False)
    return df


def hoja2_casos_x_año():
    df = pd.read_excel(RAW / "casos_totales_por_año_y_departamentos_2021_2026_dengue_perú.xlsx")
    cols_total = [c for c in df.columns if c.startswith("total")]
    df = df.drop(columns=cols_total)
    df.columns = ["departamento", "casos_2021", "casos_2022", "casos_2023", "casos_2024", "casos_2025", "casos_2026"]
    df = df[df["departamento"] != "Total"].reset_index(drop=True)
    df.to_excel(CLEAN / "2_casos_x_año_depto.xlsx", index=False)
    return df


def hoja3_forma_clinica_depto():
    df = pd.read_excel(RAW / "casos_por_tipo_de_diagnóstico_y_forma_clínica_por_departamentos_2026_dengue_perú.xlsx")
    df = df.rename(columns={
        "geo":                                        "departamento",
        "casos_DENGUE GRAVE":                         "casos_grave",
        "porcentaje_DENGUE GRAVE":                    "pct_grave",
        "casos_DENGUE CON SIGNOS DE ALARMA":          "casos_alarma",
        "porcentaje_DENGUE CON SIGNOS DE ALARMA":     "pct_alarma",
        "casos_DENGUE SIN SIGNOS DE ALARMA":          "casos_sin_alarma",
        "porcentaje_DENGUE SIN SIGNOS DE ALARMA":     "pct_sin_alarma",
    })
    df.to_excel(CLEAN / "3_forma_clinica_x_depto.xlsx", index=False)
    return df


def hoja4_forma_clinica_nacional():
    df = pd.read_excel(RAW / "casos_por_tipo_de_diagnóstico_y_forma_clínica_2025_2026_dengue_perú.xlsx")
    df = df.rename(columns={"variable": "forma_clinica"})
    df = df[df["forma_clinica"] != "TOTAL"].reset_index(drop=True)
    df.to_excel(CLEAN / "4_forma_clinica_nacional.xlsx", index=False)
    return df


def hoja5_curso_vida_sexo():
    df = pd.read_excel(RAW / "casos_y_defunciones_por_curso_de_vida_y_sexo_2026_dengue_perú.xlsx")
    df = df.rename(columns={"variable": "grupo"})
    # Nombres corruptos en el Excel fuente por encoding Windows — se reemplazan manualmente
    df["grupo"] = [
        "Niño (0 a 11 años)",
        "Adolescente (12 a 17 años)",
        "Joven (18 a 29 años)",
        "Adulto (30 a 59 años)",
        "Adulto mayor (60 años a más)",
        "Masculino",
        "Femenino",
    ]
    df.to_excel(CLEAN / "5_curso_vida_sexo.xlsx", index=False)
    return df


def hoja6_indicadores_nacionales():
    df = pd.read_excel(RAW / "tabla_de_indicadores_de_dengue_2021_2026_perú.xlsx")
    df = df.rename(columns={"tipo": "indicador"})
    df.to_excel(CLEAN / "6_indicadores_nacionales.xlsx", index=False)
    return df


def hoja7_muestra_trujillo():
    # CSV con separador ';' y columnas localidad/localcod 100% vacías
    df = pd.read_csv(RAW / "dengue_trujillo_muestra.csv", sep=";")
    df = df.drop(columns=["localidad", "localcod"])
    df.to_csv(CLEAN / "7_muestra_trujillo.csv", sep=";", index=False)
    return df


if __name__ == "__main__":
    pipeline = [
        ("1_defunciones_x_depto",    hoja1_defunciones),
        ("2_casos_x_año_depto",      hoja2_casos_x_año),
        ("3_forma_clinica_x_depto",  hoja3_forma_clinica_depto),
        ("4_forma_clinica_nacional", hoja4_forma_clinica_nacional),
        ("5_curso_vida_sexo",        hoja5_curso_vida_sexo),
        ("6_indicadores_nacionales", hoja6_indicadores_nacionales),
        ("7_muestra_trujillo",       hoja7_muestra_trujillo),
    ]

    for nombre, fn in pipeline:
        df = fn()
        print(f"OK  {nombre}: {df.shape[0]} filas x {df.shape[1]} columnas")
