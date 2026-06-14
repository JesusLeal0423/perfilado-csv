from perfiladoCSV import perfilado_csv

reporte = perfilado_csv("data/H_Rates.csv")


print("\n---- Metricas de Almacenamiento y Volumen ----")
for k, v in reporte["metricas_generales"].items():
    print(f"{k}: {v}")


print("\n---- Perfilado por Columna ----")
for col in reporte["perfil_columnas"]:
    print("---------------------------")
    for k, v in col.items():
        print(f"{k}: {v}")