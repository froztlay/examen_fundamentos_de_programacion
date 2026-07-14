def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")
def solicitar_opcion():
    try:
        opcion = int(input("Seleccione una opcion del 1 al 6"))
    except ValueError:
        print("Error: opcion ingresada invalida. Debe ingresar un número entero del 1 al 6.")
def validar_nombre(nombre):
  if nombre.strip() == "":
    return False
  return True
def validar_tipo(tipo):
  if tipo.strip() == "":
    return False
  return True
def validar_color(color):
  if color.strip() == "":
    return False
  return True
def validar_tamano(tamano):
  if tamano.upper() == "S" or tamano.upper() == "M" or tamano.upper() == "L":
    return True
  return False
def validar_tarjeta(tarjeta):
  if tarjeta.lower() == "s" or tarjeta.lower() == "n":
    return True
  return False
def validar_temporada(temporada):
  if temporada.strip() == "":
    return False
  return True
def validar_precio(precio):
  if precio > 0:
    return True
  return False
def validar_unidades(unidades):
  if unidades >= 0:
    return True
  return False
