import pandas as pd
import matplotlib.pyplot as plt
from erp import ModuloERP
from crm import ModuloCRM


class Cliente:
    def __init__(self, id_cliente, edad, genero, contrato_meses, cargos_adicionales, frecuencia_mes_actual,
                 frecuencia_total):
        self.id_cliente = id_cliente
        self.edad = edad
        self.genero = "Hombre" if genero == 1 else "Mujer"
        self.contrato_meses = contrato_meses
        self.cargos_adicionales = cargos_adicionales
        self.frecuencia_mes_actual = frecuencia_mes_actual
        self.frecuencia_total = frecuencia_total
        self.segmento_rfm = "No clasificado"

    def mostrar_info(self):
        print(
            f"ID: {self.id_cliente} | {self.genero}, {self.edad} años | Contrato: {self.contrato_meses} meses | Segmento: {self.segmento_rfm}")


class SistemaGimnasio:
    def __init__(self, ruta_csv):
        self.clientes = []
        self.modulo_erp = ModuloERP()
        self.modulo_crm = ModuloCRM()
        self.cargar_datos(ruta_csv)

    def cargar_datos(self, ruta_csv):
        import numpy as np
        from datetime import datetime, timedelta

        try:
            df = pd.read_csv(ruta_csv)
            self.df_base = df  # Guardamos el DataFrame para el Dashboard

            # --- NUEVO: GENERADOR REALISTA DE FECHAS PARA EL GRÁFICO ---
            np.random.seed(42)
            # Creamos los últimos 7 días
            fechas_semana = [(datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d') for i in range(7)]
            fechas_semana.reverse()  # Ordenamos de más antiguo a hoy

            # Le damos "pesos" para generar picos y valles (ej. 25% de visitas el primer día, 5% el domingo)
            probabilidades = [0.25, 0.20, 0.15, 0.10, 0.10, 0.05, 0.15]

            # Asignamos estas fechas a todos los clientes actuales
            self.df_base['fecha_transaccion'] = np.random.choice(fechas_semana, size=len(self.df_base),
                                                                 p=probabilidades)
            # -----------------------------------------------------------

            print(f"✅ Base de datos '{ruta_csv}' cargada exitosamente.")

            for index, row in df.iterrows():
                nuevo_cliente = Cliente(
                    id_cliente=index,
                    edad=row['Age'],
                    genero=row['gender'],
                    contrato_meses=row['Contract_period'],
                    cargos_adicionales=row['Avg_additional_charges_total'],
                    frecuencia_mes_actual=row['Avg_class_frequency_current_month'],
                    frecuencia_total=row['Avg_class_frequency_total']
                )
                self.clientes.append(nuevo_cliente)
                self.modulo_erp.ingresos_totales += row['Avg_additional_charges_total']

            print(f"✅ ¡Se procesaron {len(self.clientes)} clientes!")

        except FileNotFoundError:
            print(f"❌ Error: No se encontró el archivo {ruta_csv}.")

    def registrar_cargo_adicional(self, id_cliente, monto_cargo):
        from datetime import datetime  # Importamos la librería de tiempo
        import pandas as pd

        print(f"\n🛒 [SISTEMA CENTRAL] Procesando compra de ${monto_cargo:.2f} para el cliente {id_cliente}...")
        cliente_encontrado = next((c for c in self.clientes if c.id_cliente == id_cliente), None)

        if cliente_encontrado:
            cliente_encontrado.cargos_adicionales += monto_cargo
            print(f"✅ [SISTEMA CENTRAL] Compra registrada en el perfil del cliente.")

            # 1. Avisamos al ERP (Finanzas)
            self.modulo_erp.registrar_asiento_contable(id_cliente, monto_cargo)

            # 2. NUEVO: Avisamos a la Base de Datos para que el Gráfico suba
            fecha_hoy = datetime.now().strftime('%Y-%m-%d')
            nueva_operacion = pd.DataFrame({'fecha_transaccion': [fecha_hoy]})
            self.df_base = pd.concat([self.df_base, nueva_operacion], ignore_index=True)
            print(f"📈 [DATOS] Nueva operación registrada con fecha {fecha_hoy} para el Dashboard.")

        else:
            print("❌ Error: Cliente no encontrado.")

    def auditar_riesgo_abandono(self):
        print("\n🔍 [SISTEMA CENTRAL] Iniciando auditoría automática nocturna de inactividad...")
        contador = 0
        for cliente in self.clientes:
            if cliente.frecuencia_mes_actual == 0.0:
                self.modulo_crm.disparar_alerta_desercion(cliente.id_cliente)
                contador += 1
                if contador == 5:
                    print("   ... (Mostrando solo las primeras 5 alertas para la demo)")
                    break
        print(f"📊 Auditoría finalizada. Clientes detectados en riesgo: {len(self.modulo_crm.clientes_en_riesgo)}")

    def clasificar_rfm(self):
        print("\n🧠 [INTELIGENCIA DE NEGOCIOS] Ejecutando Segmentación RFM...")

        # Diccionario para guardar nuestros "chuleteros" o ejemplos
        ejemplos = {"VIP": None, "Estándar": None, "Recuperable": None, "En Riesgo / Perdido": None}

        for c in self.clientes:
            # Lógica de segmentación
            if c.frecuencia_mes_actual >= 2.0 and c.cargos_adicionales > 100:
                c.segmento_rfm = "VIP"
            elif c.frecuencia_mes_actual == 0.0:
                c.segmento_rfm = "En Riesgo / Perdido"
            elif c.frecuencia_mes_actual > 0 and c.frecuencia_mes_actual < 2.0:
                c.segmento_rfm = "Recuperable"
            else:
                c.segmento_rfm = "Estándar"

            # Si aún no tenemos un ejemplo para este segmento, lo guardamos
            if ejemplos[c.segmento_rfm] is None:
                ejemplos[c.segmento_rfm] = c.id_cliente

        print("✅ Clientes segmentados exitosamente y guardados en el sistema.")

        # Imprimimos la ayuda memoria
        print("\n💡 TIP PARA LA PRESENTACIÓN - Usa estos IDs de ejemplo:")
        for segmento, id_ejemplo in ejemplos.items():
            print(f"   - Para ver un cliente {segmento}: Ingresa el ID {id_ejemplo}")

    def generar_dashboard(self):
        print("\n📈 [DASHBOARD] Generando Tablero de Control Gerencial...")
        import matplotlib.pyplot as plt

        plt.close('all')

        # ---------------------------------------------------------
        # PREPARACIÓN DE DATOS PARA GRÁFICO 2 (Segmentación RFM)
        # ---------------------------------------------------------
        segmentos = {"VIP": 0, "Estándar": 0, "Recuperable": 0, "En Riesgo / Perdido": 0}

        for c in self.clientes:
            # Usamos getattr por si generas el dashboard ANTES de ejecutar la Opción 4
            seg = getattr(c, 'segmento_rfm', 'No clasificado')
            if seg in segmentos:
                segmentos[seg] += 1

        # Configuramos la figura principal con los 3 espacios
        fig, axs = plt.subplots(1, 3, figsize=(15, 5))
        fig.suptitle('Tablero de Control Gerencial - Gimnasio', fontsize=16, fontweight='bold')

        # ---------------------------------------------------------
        # 1. Gráfico de Evolución Temporal (Conteo Real del DataFrame actualizado)
        # ---------------------------------------------------------
        if 'fecha_transaccion' in self.df_base.columns:
            # Contamos exactamente cuántas operaciones hay por fecha en el DataFrame actual
            conteo_diario = self.df_base['fecha_transaccion'].value_counts().sort_index()
            dias = conteo_diario.index.tolist()
            operaciones = conteo_diario.values.astype(int).tolist()
        else:
            dias = ['Sin Fechas']
            operaciones = [0]

        # Dibujamos la línea
        axs[0].plot(dias, operaciones, marker='o', linestyle='-', color='purple', linewidth=2.5, markersize=6)

        # ---> INICIO DEL TRUCO DEL CONSULTOR (Etiqueta de Datos) <---
        if len(operaciones) > 0:
            # Esto imprimirá el número exacto de operaciones sobre el último punto (el día de hoy)
            axs[0].annotate(f'{operaciones[-1]}',
                            xy=(dias[-1], operaciones[-1]),
                            xytext=(0, 10),
                            textcoords='offset points',
                            ha='center',
                            fontweight='bold',
                            color='purple',
                            fontsize=12)
        # ---> FIN DEL TRUCO <---

        axs[0].set_ylabel('Volumen de Operaciones')

        # Ajuste inteligente del eje Y adaptado a tus datos reales
        if len(operaciones) > 0:
            ymin = max(0, min(operaciones) - 10)
            ymax = max(operaciones) + 15
            axs[0].set_ylim(ymin, ymax)

        axs[0].set_title('1. Evolución Semanal (Operaciones)')
        axs[0].tick_params(axis='x', rotation=45)
        axs[0].grid(True, linestyle='--', alpha=0.6)

        # ---------------------------------------------------------
        # 2. Gráfico de Pastel RFM (Fase 3)
        # ---------------------------------------------------------
        # Filtramos los segmentos que estén en 0 para no mostrar pedazos vacíos
        labels = [k for k, v in segmentos.items() if v > 0]
        sizes = [v for k, v in segmentos.items() if v > 0]

        if len(sizes) > 0:
            # Colores estratégicos para la presentación
            axs[1].pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90,
                       colors=['gold', 'lightblue', 'orange', 'red'])
        else:
            axs[1].text(0.5, 0.5, 'Ejecute la Opción 4 primero', ha='center', va='center')

        axs[1].set_title('2. Segmentación (Fase 3)')

        # ---------------------------------------------------------
        # 3. Indicador Financiero KPI (Módulo ERP)
        # ---------------------------------------------------------
        axs[2].axis('off')  # Apagamos las líneas de las coordenadas porque solo es texto
        axs[2].text(0.5, 0.6, '3. KPI: Ingresos Totales (ERP)', ha='center', va='center', fontsize=14)
        axs[2].text(0.5, 0.4, f'${self.modulo_erp.ingresos_totales:,.2f}', ha='center', va='center', fontsize=24,
                    fontweight='bold', color='green')

        # Ajustamos los márgenes y mostramos la ventana
        plt.tight_layout()
        plt.show()

    def guardar_cambios(self):
        print("\n💾 [SISTEMA] Empaquetando datos y generando archivo de respaldo...")

        datos_actualizados = []

        # Usamos 'enumerate' para empatar al cliente con su fecha en el DataFrame original
        for i, c in enumerate(self.clientes):
            datos_actualizados.append({
                'ID_Cliente': c.id_cliente,
                'Frecuencia': c.frecuencia_mes_actual,
                'Cargos_Adicionales': c.cargos_adicionales,
                'Segmento_RFM': getattr(c, 'segmento_rfm', 'No clasificado'),
                'Fecha_Transaccion': self.df_base.iloc[i]['fecha_transaccion']
            })

        df_exportar = pd.DataFrame(datos_actualizados)
        nombre_archivo = 'base_actualizada_gimnasio.csv'
        df_exportar.to_csv(nombre_archivo, index=False)

        print(f"✅ ¡Éxito! Base de datos guardada con éxito en: '{nombre_archivo}'.")