# data-dengue — Análisis de muertes por dengue en el Perú

> **Caso de portafolio de datos.** De datos abiertos del Estado a un reporte que
> responde una pregunta de salud pública. Aquí cuento **qué hice, por qué y cómo**.
> Autor: Joseph Gonzales — Ing. Industrial / Analista de datos.

![estado](https://img.shields.io/badge/estado-en%20curso-yellow)

---

## 1. La pregunta
El 2026 es el peor año de dengue activo en el Perú: **112,610 casos y 148 muertes** (brote activo SE 45).
La pregunta: **¿por qué muere la gente que muere, y dónde?**
No es lo mismo tener muchos casos que tener muchos muertos.

## 2. El hallazgo que la dispara

| Región | Casos | Muertes | % graves que mueren |
|---|---|---|---|
| San Martín | 10,451 | 18 | 28% |
| **Lambayeque** | 18,343 | **33** | **46%** |

Lambayeque no solo tiene más muertes — convierte casi el doble de casos graves en muertes que San Martín, una región con menos recursos.

---

## 3. La hipótesis

> El problema no es llegar al sistema de salud. Es lo que pasa después.

En Lambayeque el acceso es fácil → el paciente va una vez, se va confiado → nadie lo llama en los días 4-6 (ventana crítica post-fiebre) → llega de emergencia cuando ya es tarde.

San Martín por necesidad retiene más tiempo a sus pacientes → menor mortalidad a pesar de menos recursos.

**Variables no controladas:** calidad del personal médico, automedicación (ibuprofeno contraindicado en dengue), comorbilidades, variantes del virus, factor climático (El Niño → más criaderos).

---

## 4. La propuesta

Protocolo de **llamada activa días 4-6** post-diagnóstico, priorizando:
- **Mujeres** — llegan con más signos de alarma, probable demora por carga del hogar
- **Adultos mayores (60+)** — 0.50% letalidad con solo 8% de los casos
- **Niños (0-11)** — 0.15% letalidad, llegan con signos desde los 4 años

No requiere infraestructura nueva — requiere organización y protocolo.

---

## 5. El proceso de datos

| Paso | Qué hice | Dónde |
|---|---|---|
| **Fuente** | CDC-MINSA Sala Situacional SE 45-2026 | `datos/raw/` |
| **Limpieza** | 7 hojas limpiadas con pandas | `datos/limpio/` |
| **Base de datos** | 7 tablas cargadas a PostgreSQL | `datos/limpio/` |
| **Análisis SQL** | 7 scripts con hallazgos y cruce de tablas | `analisis/` |
| **Reporte** | Power BI (en curso) | `reporte/` |

### Decisiones clave
- Usar `defunciones_dengue` (confirmadas), NO `defunciones` totales (incluye en investigación)
- Usar corte SE 45 en todos los años para que sean comparables
- Objetivo: bajar muertes absolutas, no la letalidad %

---

## 6. Estructura del repo

```
data-dengue/
├── README.md
├── datos/
│   ├── raw/          ← archivos originales CDC-MINSA
│   └── limpio/       ← 7 tablas limpias (Excel + CSV)
├── analisis/
│   ├── 01_exploracion.sql
│   ├── 02_muertes_x_depto.sql
│   ├── 03_graves_vs_muertes.sql
│   ├── 04_casos_x_año.sql
│   ├── 05_poblacion_vulnerable.sql
│   ├── 06_analisis_trujillo.sql
│   └── 07_resumen_hipotesis.sql
└── reporte/          ← Power BI (próximo paso)
```

---

## 7. Estado

- [x] Pregunta e hipótesis definidas
- [x] Datos descargados de CDC-MINSA (SE 45-2026)
- [x] Limpieza con pandas — 7 hojas
- [x] Carga a PostgreSQL — base de datos `dengue_2026`
- [x] Análisis SQL — 7 scripts
- [ ] Reporte Power BI
- [ ] Publicación

---

## 8. Fuentes
- CDC-MINSA — Sala Situacional del Dengue, SE 45-2026
- Plataforma Nacional de Datos Abiertos (datosabiertos.gob.pe)
- OPS/OMS — guías de manejo clínico del dengue
