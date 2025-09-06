import os
import openpyxl

def actualizar_precios(ruta_nube, ruta_akadia, col_isbn_nube, col_precio_nube, col_editorial_nube,
                       col_isbn_akadia, col_precio_akadia, ruta_salida_excel, ruta_salida_txt):
    wb_nube = openpyxl.load_workbook(ruta_nube)
    wb_akadia = openpyxl.load_workbook(ruta_akadia)

    sheet_nube = wb_nube.active
    sheet_akadia = wb_akadia.active

    contador_actualizados = 0
    no_encontrados = []

    for row2 in sheet_akadia.iter_rows(min_row=2, max_row=sheet_akadia.max_row):
        isbn_akadia = row2[col_isbn_akadia].value
        precio_nuevo = row2[col_precio_akadia].value
        encontrado = False

        for row in sheet_nube.iter_rows(min_row=2, max_row=sheet_nube.max_row):
            if row[col_isbn_nube].value == isbn_akadia and row[col_editorial_nube].value.casefold() == "akadia":
                row[col_precio_nube].value = precio_nuevo
                contador_actualizados += 1
                encontrado = True
                break

        if not encontrado:
            titulo = row2[col_isbn_akadia + 1].value if col_isbn_akadia + 1 < len(row2) else "Título desconocido"
            no_encontrados.append((isbn_akadia, titulo))

    # Guardar resultados
    wb_nube.save(ruta_salida_excel)

    with open(ruta_salida_txt, "w", encoding="utf-8") as f:
        for isbn, titulo in no_encontrados:
            f.write(f"{isbn}, {titulo}\n")

    return contador_actualizados, len(no_encontrados)