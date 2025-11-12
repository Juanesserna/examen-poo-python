from paciente import Paciente

class PacienteUrgencias(Paciente):
    RECARGO_URGENCIAS = 50000
    def __init__(self, nombre, identificacion, dias_hospitalizacion, prioridad:int):
        super().__init__(nombre, identificacion, dias_hospitalizacion)
        self.__prioridad = prioridad
        self.paciente = "Paciente Urgencias"
        
    def get_prioridad(self):
        return self.__prioridad

    def get_mostrar_informacion(self):
        return f"Los datos del paciente son:\n Nombre {self.get_nombre()} \n identificacion: {self.get_identificacion()} \n dias hospitalizado {self.get_dias_hospitalizado()}\n Prioridad {self.__prioridad}"
    
    def set_calcular_costo_tratamiento(self):
        try:
            costo_tratamiento = self.get_costo_base_servicio()+self.RECARGO_URGENCIAS
            if costo_tratamiento < 0:
                raise ValueError("El costo de tratamiento no puede ser menor a cero")
            else:
                return costo_tratamiento
        except (ValueError,TypeError):
            print("No se logro calcular el costo tratamiento")
            return 0
    
    def get_obtener(self):
        return self.paciente
    
    def get_caracteristicas(self):
        return self.get_prioridad()