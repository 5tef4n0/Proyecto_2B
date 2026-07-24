from sistema_central import SistemaGimnasio

def menu_principal():
    ruta_archivo = 'gym_churn_us.csv'
    mi_gimnasio = SistemaGimnasio(ruta_archivo)

    if not mi_gimnasio.clientes:
        return

    while True:
        print("\n" + "="*45)
        print("   SISTEMA DE GESTIÓN (FIRMA CONSULTORA)")
        print("="*45)
        print("1. Ver información de un cliente (Core)")
        print("2. Registrar venta extra (Dispara ERP)")
        print("3. Ejecutar auditoría de inactividad (Dispara CRM)")
        print("4. Ejecutar Segmentación RFM (Fase 3)")
        print("5. Abrir Dashboard Gerencial Visual (Fase 4)")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            id_buscado = int(input("Ingrese el ID del cliente (ej. 0, 1, 2): "))
            if 0 <= id_buscado < len(mi_gimnasio.clientes):
                mi_gimnasio.clientes[id_buscado].mostrar_info()
            else:
                print("ID no válido.")

        elif opcion == '2':
            id_buscado = int(input("Ingrese el ID del cliente que realiza la compra: "))
            monto = float(input("Ingrese el monto (ej. 15.50): "))
            mi_gimnasio.registrar_cargo_adicional(id_buscado, monto)

        elif opcion == '3':
            mi_gimnasio.auditar_riesgo_abandono()

        elif opcion == '4':
            mi_gimnasio.clasificar_rfm()

        elif opcion == '5':
            mi_gimnasio.generar_dashboard()

        elif opcion == '6':
            mi_gimnasio.guardar_cambios()
            print("Saliendo del sistema de forma segura... ¡Hasta pronto!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu_principal()
