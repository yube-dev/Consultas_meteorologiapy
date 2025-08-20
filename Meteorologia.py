import requests

url = "https://www.meteorologia.gov.py/emas/data.json"

respuesta = requests.get(url)

if respuesta.status_code == 200:
    datos = respuesta.json()
    estaciones = datos["estaciones"]
    nombre_codigo = dict()
    for clave in estaciones.keys():
        nombre = estaciones[clave]["metadatos"]["nombre"]
        nombre_codigo[nombre] = clave
    for i, estacion in enumerate(nombre_codigo.keys(), start=1):
        print(f"{i}: {estacion}")
    numero_estacion = int(input("Por favor, ingrese el numero de estacion: "))
    estacion_seleccionada = list(nombre_codigo.keys())[numero_estacion - 1]
    print("\n--------------------------------------------------------------------")
    print(
        f"{estacion_seleccionada.upper()} su codigo es {nombre_codigo[estacion_seleccionada]}"
    )
    print("--------------------------------------------------------------------\n")
    codigo_estacion_seleccionada = nombre_codigo[estacion_seleccionada]
    texto_archivo = ""
    fecha = ""

    for parametro, valor in estaciones[codigo_estacion_seleccionada][
        "ultima_observacion"
    ].items():
        if parametro == "fecha":
            texto = f"{parametro:<20}: {valor['local']}"
            print(texto)
        else:
            if valor["unidad_medida"] == "":
                texto = f"{parametro:<20}: {valor['valor']}"
            else:
                texto = f"{parametro:<20}: {valor['valor']}[{valor['unidad_medida']}]"
            print(texto)
        texto_archivo += texto + "\n"

        with open(f"{estacion_seleccionada}.txt", "w", encoding="utf-8") as archivo:
            archivo.write(texto_archivo)
else:
    print(f"No fue posible hacer la consulta : {respuesta.status_code}")
