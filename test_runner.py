from price_changer import actualizar_precios
import os

base = os.path.dirname(os.path.abspath(__file__))
archivos = os.path.join(base, "archivos")
resultados = os.path.join(base, "resultados")

contador, errores = actualizar_precios(
    ruta_nube=os.path.join(archivos, "excel_nube.xlsx"),
    ruta_akadia=os.path.join(archivos, "excel_akadia.xlsx"),
    col_isbn_nube=0,
    col_precio_nube=3,
    col_editorial_nube=5,
    col_isbn_akadia=0,
    col_precio_akadia=2,
    ruta_salida_excel=os.path.join(resultados, "excel_nube_actualizado.xlsx"),
    ruta_salida_txt=os.path.join(resultados, "libros_akadia_no_encontrados.txt")
)

print(f" Precios actualizados: {contador}")
print(f" Libros no encontrados: {errores}")