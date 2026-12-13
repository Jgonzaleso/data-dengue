"""Limpieza de los datos de dengue (CDC MINSA, Sala Situacional, corte SE 45 - 2026).

Lee 7 fuentes de datos/raw/, escribe 7 tablas limpias en datos/limpio/
y al final ejecuta validaciones de calidad (completitud, consistencia,
integridad de llaves). Si una validación falla, el script se detiene.

Uso:  python -X utf8 limpieza.py
"""
import pandas as pd
from pathlib import Path

BASE  = Path(__file__).resolve().parent
RAW   = BASE / "datos" / "raw"
CLEAN = BASE / "datos" / "limpio"
CLEAN.mkdir(parents=True, exist_ok=True)

GRUPOS_EDAD = [
    "Niño (0 a 11 años)",
    "Adolescente (12 a 17 años)",
    "Joven (18 a 29 años)",
    "Adulto (30 a 59 años)",
    "Adulto mayor (60 años a más)",
]
GRUPOS_SEXO = ["Masculino", "Femenino"]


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
    # Antes los nombres se reemplazaban a mano por posición: si el CDC cambiaba el
    # orden de las filas, los grupos quedaban mal etiquetados sin aviso.
    # Ahora se normaliza el texto y se valida que estén exactamente los 7 grupos.
    df["grupo"] = df["grupo"].astype(str).str.strip()
    esperados = set(GRUPOS_EDAD) | set(GRUPOS_SEXO)
    encontrados = set(df["grupo"])
    assert encontrados == esperados, f"Grupos inesperados en hoja 5: {encontrados ^ esperados}"
    # NOTA: las defunciones de esta tabla son TOTALES (incluyen en investigación),
    # no solo confirmadas como en la hoja 1. Ver validaciones y README.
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


def validar(t):
    """Controles de calidad de datos (dimensiones ISO/IEC 25012: completitud,
    consistencia, unicidad e integridad). Recibe un dict nombre -> DataFrame."""
    d1 = t["1_defunciones_x_depto"]
    d3 = t["3_forma_clinica_x_depto"]
    d5 = t["5_curso_vida_sexo"]
    d6 = t["6_indicadores_nacionales"]
    d7 = t["7_muestra_trujillo"]

    def dato_nacional(indicador, año="2026"):
        col = next(c for c in d6.columns if str(c) == año)
        return int(d6.loc[d6["indicador"] == indicador, col].iloc[0])

    # Unicidad: un departamento por fila (24 departamentos + Callao)
    assert d1["geo"].is_unique and len(d1) == 25, "Hoja 1: departamentos duplicados o faltantes"

    # Consistencia: la suma por departamento cuadra con el total nacional
    casos_nac = dato_nacional("Casos totales")
    assert d1["casos"].sum() == casos_nac, "Hoja 1: casos no cuadran con el total nacional"

    # Integridad de llaves: el JOIN geo = departamento no pierde filas
    faltan = set(d1["geo"]) ^ set(d3["departamento"])
    assert not faltan, f"JOIN hoja 1 - hoja 3 pierde departamentos: {faltan}"

    # Consistencia: edad y sexo suman el total nacional de casos
    edad = d5[d5["grupo"].isin(GRUPOS_EDAD)]
    sexo = d5[d5["grupo"].isin(GRUPOS_SEXO)]
    assert edad["casos"].sum() == casos_nac and sexo["casos"].sum() == casos_nac, "Hoja 5: casos no cuadran"

    # Definición de muerte: confirmadas (hoja 1) vs totales (hoja 5 y 6)
    muertes_conf = int(d1["defunciones_dengue"].sum())
    muertes_tot  = dato_nacional("Defunciones totales")
    assert edad["defunciones"].sum() == muertes_tot, "Hoja 5: defunciones no cuadran con el total nacional"

    años = d7["ano"]
    print("\nVALIDACIONES OK")
    print(f"  Casos 2026 (nacional):            {casos_nac:,}")
    print(f"  Muertes confirmadas (hoja 1):     {muertes_conf}")
    print(f"  Muertes totales (hojas 5 y 6):    {muertes_tot}  <- incluye en investigación")
    print(f"  Muestra Trujillo: años {años.min()}-{años.max()} (no incluye 2026)")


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

    tablas = {}
    for nombre, fn in pipeline:
        df = fn()
        tablas[nombre] = df
        print(f"OK  {nombre}: {df.shape[0]} filas x {df.shape[1]} columnas")

    validar(tablas)
