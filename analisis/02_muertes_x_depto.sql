-- 02_muertes_x_depto.sql
-- Donde se concentran las muertes y la letalidad real por depto
-- Usamos defunciones_dengue (confirmadas), no defunciones totales

-- Muertes absolutas por departamento
SELECT geo, defunciones_dengue, casos
FROM defunciones_x_depto
WHERE defunciones_dengue > 0
ORDER BY defunciones_dengue DESC;

-- Letalidad real calculada
-- ::decimal evita division entera que redondea mal
SELECT geo, defunciones_dengue, casos,
       ROUND((defunciones_dengue::decimal / casos) * 100, 2) AS letalidad_real
FROM defunciones_x_depto
WHERE casos > 0
ORDER BY letalidad_real DESC;