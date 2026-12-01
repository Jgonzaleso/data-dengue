# data-dengue — Análisis de muertes por dengue en el norte del Perú

> **Caso de portafolio de datos.** De datos abiertos del Estado a un reporte que
> responde una pregunta de negocio. Aquí cuento **qué hice, por qué y cómo**.
> Autor: Joseph Gonzales — Ing. Industrial / Analista de datos.

![estado](https://img.shields.io/badge/estado-en%20curso-yellow)

---

## 1. La pregunta
El 2026 fue el peor año de dengue en el Perú: **89,353 casos y 101 muertes**
(+172 % vs 2025). La pregunta: **¿por qué se muere la gente que se muere, y dónde?**
No es lo mismo tener muchos casos que tener muchos muertos.

## 2. El dato que la dispara
No murió más gente donde hubo más casos (CDC-MINSA, SE 43–2026):

| Región | Casos | Muertes | Letalidad |
|---|---|---|---|
| La Libertad | 17,953 | 7 | 0.04 % |
| Lambayeque | 11,506 | 25 | **0.22 %** |

Menos casos en Lambayeque, pero **~5× más letalidad**. Eso es lo que voy a analizar.

---

## 3. El proceso de datos (cómo lo hice)

> El detalle de cada paso queda en el repo para que sea **reproducible**.

| Paso | Qué hice | Dónde queda |
|---|---|---|
| **1. Fuente** | Identifiqué y descargué los datos oficiales del Estado (CDC-MINSA / datos abiertos). | `datos/raw/` (CSV tal cual) |
| **2. Limpieza** | Normalicé nombres, tipos, fechas; separé *confirmados* de *sospechosos* (no mezclar); quité duplicados. | `analisis/` (scripts) |
| **3. Base de datos** | Armé la tabla limpia y lista para analizar (casos y muertes por región/semana). | `datos/limpio/` |
| **4. Análisis** | Calculé letalidad por región, comparé casos vs muertes, crucé con la ventana crítica. | `analisis/` |
| **5. Reporte** | Construí el tablero / reporte final (Power BI) con el hallazgo y la recomendación. | `reporte/` |
| **6. Auditoría** | Verifiqué cada cifra contra la fuente antes de publicar. | — |

### Por qué estas decisiones
- **Fuente única y citada:** los periódicos mezclan semanas y "sospechosos" con
  "confirmados"; por eso uso una sola fuente oficial a una fecha fija.
- **Letalidad, no casos:** la pregunta es de muertes, así que el indicador clave es
  **letalidad = muertes / casos**, no el conteo bruto.
- **Honestidad (correlación ≠ causa):** el "5×" se reporta como **hipótesis**
  ("los datos sugieren"), no como verdad cerrada.

---

## 4. Un caso, varios análisis (varios videos)
Este es **un solo proyecto de datos**. El dengue se cubre por ángulos, y **cada ángulo
es un análisis** (y un video del canal) que **comparte los mismos datos limpios**:

| # | Ángulo / análisis | Pregunta | Estado |
|---|---|---|---|
| 01 | Letalidad por región | ¿Por qué mueren más donde hay menos casos? | 🎬 en curso |
| 02 | Geografía / acceso | ¿La gente muere por estar lejos de una posta? | ⬜ |
| 03 | Tratamiento | ¿Los que llegan reciben el manejo correcto? | ⬜ |
| 04 | Prevención | ¿Por qué los mismos distritos revientan cada año? | ⬜ |
| 05 | Estacionalidad | ¿Cuándo arranca la temporada y por qué? | ⬜ |

## 5. Estructura del repo
```
data-dengue/
├─ README.md                 ← pregunta + proceso + índice de análisis
├─ datos/
│   ├─ raw/                  ← CSVs del Estado, tal como se descargaron
│   └─ limpio/               ← base de datos ya procesada (compartida)
├─ analisis/
│   ├─ 01-letalidad-regiones/   ← un análisis = un video
│   ├─ 02-geografia-acceso/
│   └─ ...                       ← se agregan a medida que avanzo
└─ reporte/                  ← Power BI / reporte final + capturas
```

## 6. Fuentes
- CDC-MINSA — Sala Situacional del Dengue, SE 43–2026.
- Plataforma Nacional de Datos Abiertos (datosabiertos.gob.pe).
- OPS/OMS — guías de manejo clínico del dengue.

## 7. Estado y siguientes pasos
- [x] Pregunta, fuente y dato clave definidos.
- [ ] Descargar los CSVs de casos/muertes por región y distrito → `datos/raw/`.
- [ ] Limpiar y armar la base de datos → `datos/limpio/`.
- [ ] Análisis de letalidad (La Libertad vs Lambayeque) → `analisis/`.
- [ ] Reporte en Power BI → `reporte/`.
- [ ] Auditoría de cifras y publicación.
