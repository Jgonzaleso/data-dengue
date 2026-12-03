-- 01_exploracion.sql
-- Verificacion inicial de tablas cargadas en dengue_2026

-- Cuantas filas tiene cada tabla
SELECT 'defunciones_x_depto'   AS tabla, COUNT(*) AS filas FROM defunciones_x_depto   UNION ALL
SELECT 'forma_clinica_x_depto',           COUNT(*)          FROM forma_clinica_x_depto UNION ALL
SELECT 'forma_clinica_nacional',          COUNT(*)          FROM forma_clinica_nacional UNION ALL
SELECT 'curso_vida_sexo',                 COUNT(*)          FROM curso_vida_sexo        UNION ALL
SELECT 'indicadores_nacionales',          COUNT(*)          FROM indicadores_nacionales UNION ALL
SELECT 'muestra_trujillo',                COUNT(*)          FROM muestra_trujillo;