class ModuloERP:
    def __init__(self):
        self.ingresos_totales = 0.0

    def registrar_asiento_contable(self, id_cliente, monto):
        self.ingresos_totales += monto
        # EJEMPLO DE LO QUE DEBES PONER EN TU OPCIÓN DE VENTA (ERP):
        self.ingresos_totales += monto

        # MAGIA AQUÍ: Agregamos una operación real al DataFrame en vivo para que el gráfico la cuente sí o sí
        if hasattr(self, 'sistema_central_ref') and self.sistema_central_ref.df_base is not None:
            import pandas as pd
            from datetime import datetime
            hoy_str = datetime.now().strftime('%Y-%m-%d')
            nueva_fila = pd.DataFrame([{'fecha_transaccion': hoy_str}])
            self.sistema_central_ref.df_base = pd.concat([self.sistema_central_ref.df_base, nueva_fila],
                                                         ignore_index=True)
        print(f"\n💰 [ERP FINANCIERO] Asiento Contable automático: Ingreso de ${monto:.2f} registrado (Cliente {id_cliente}).")
        print(f"   -> Total actual en caja general: ${self.ingresos_totales:.2f}\n")