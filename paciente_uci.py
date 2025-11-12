from paciente import Paciente

class PacienteUCI(Paciente):
    COSTO_DIA_UCI = 800000
    def __init__(self, nombre, identificacion, dias_hospitalizacion, soporte:bool):
        super().__init__(nombre, identificacion, dias_hospitalizacion)
        self.__soporte_vital = soporte
        self.paciente = "Paciente UCI"
        
    def get_soporte_vital(self):
        return self.__soporte_vital
    
    def get_mostrar_informacion(self):
        return f"Los datos del paciente son:\n Nombre {self.get_nombre()} \n identificacion: {self.get_identificacion()} \n dias hospitalizado {self.get_dias_hospitalizado()}\n soporte {self.__soporte_vital}"
    
    def set_calcular_costo_tratamiento(self):
        try:
            costo_tratamiento = self.get_costo_base_servicio() + (self.get_dias_hospitalizado() * self.COSTO_DIA_UCI)
            if costo_tratamiento < 0:
                raise ValueError ("El costo de tratamiento no puede ser menor a cero")
            else:
                return costo_tratamiento
        except (ValueError,TypeError):
            print("No se logro calcular el costo tratamiento")
            return 0
    
    def get_obtener(self):
        return self.paciente
    
    def get_caracteristicas(self):
        return self.get_soporte_vital()