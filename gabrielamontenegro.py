def ejercicio_1():
    print("Bienvenido a Sistema Experto para Diagnóstico de Fallas en un Automóvil")

    falla_1= input("¿Su carro arranca? (SI/NO): ").strip().lower()
    falla_2= input("¿Las luces del tablero están encendido (SI/NO): ").strip().lower()
    falla_3= input("¿Se apaga al acelerar? (SI/NO): ").strip().lower()
    falla_4= input("¿Tiene humo negro por el escape? (SI/NO): ").strip().lower()
    falla_5= input("¿Tiene humo blanco constante? (SI/NO): ").strip().lower()

    if falla_1 == "no" and falla_2 == "no":
        print("Posible causa: batería descargada.")
    elif falla_1 == "no" and falla_2 =="si":
        print("Posible causa: fallo en el motor de arranque.")
    elif falla_1 == "si" and falla_3 == "si":
        print("Posible causa: problema en el suministro de combustible.")
    elif falla_4 == "si":
        print(" Posible causa: mezcla rica de combustible.")
    elif falla_5 == "si":
        print(" Posible causa: falla en la junta de culata.")
    else:
        print("No hay diagnostico para las fallas mencionadas.")

if __name__ == "__main__":
    ejercicio_1()
