class ModuloCRM:
    def init(self):
        self.clientes_en_riesgo = []

    def disparar_alerta_desercion(self, id_cliente):
        if id_cliente not in self.clientes_en_riesgo:
            self.clientes_en_riesgo.append(id_cliente)
            print(f"🚨 [CRM ALERTA] ¡Cliente {id_cliente} en Riesgo de Deserción (0 visitas este mes)!")