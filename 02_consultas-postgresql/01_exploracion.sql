-- 01_exploracion.sql
-- Verificacion inicial de tablas cargadas en dengue_2026

-- Cuantas filas tiene cada tabla (esperado entre parentesis)
SELECT 'defunciones_x_depto'   AS tabla, COUNT(*) AS filas FROM defunciones_x_depto   UNION ALL  -- (25)
SELECT 'casos_x_año_depto',               COUNT(*)          FROM "casos_x_año_depto"   UNION ALL  -- (25)
SELECT 'forma_clinica_x_depto',           COUNT(*)          FROM forma_clinica_x_depto UNION ALL  -- (25)
SELECT 'forma_clinica_nacional',          COUNT(*)          FROM forma_clinica_nacional UNION ALL -- (5)
SELECT 'curso_vida_sexo',                 COUNT(*)          FROM curso_vida_sexo        UNION ALL -- (7)
SELECT 'indicadores_nacionales',          COUNT(*)          FROM indicadores_nacionales UNION ALL -- (12)
SELECT 'muestra_trujillo',                COUNT(*)          FROM muestra_trujillo;               -- (2000)

-- Definicion de muerte: confirmadas vs totales
-- Confirmadas (defunciones_dengue) = 110 -> se usan por departamento
-- Totales (incluye en investigacion) = 148 -> unico desglose por edad y sexo
SELECT SUM(defunciones_dengue) AS muertes_confirmadas
FROM defunciones_x_depto;

SELECT SUM(defunciones) AS muertes_totales
FROM curso_vida_sexo
WHERE grupo NOT IN ('Masculino', 'Femenino');
