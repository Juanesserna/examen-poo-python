from paciente import Paciente
# Se importa la clase padre

class Paciente_general(Paciente):
    # se crea paciente general donde se indica que contendra a la clase padre para poder heredarla
    def __init__(self, nombre, identificacion, dias_hospitalizacion, tipo_consulta:str):
        # Se indica que atributos heredara
        super().__init__(nombre, identificacion, dias_hospitalizacion)
        self.__descuento_eps = 0.20
        self.__tipo_consulta = tipo_consulta
        self.paciente = "Paciente General"
    
    # Metodo para desencapsular el tipo de consulta
    def get_tipo_consulta(self):
        return self.__tipo_consulta
    
    # metodo para mostrar info
    def get_mostrar_informacion(self):
        return f"Los datos del paciente son:\n Nombre {self.get_nombre()} \n identificacion: {self.get_identificacion()} \n dias hospitalizado {self.get_dias_hospitalizado()}\n tipo consulta {self.__tipo_consulta}"
    
    # Se usa el metodo abstracto definido en la clase padre
    def set_calcular_costo_tratamiento(self):
        # Se crea try para que calcule el costo del tratamiento y se valida que si se entrega un valor fuera de los limites y / o un tipo de valor erroneo 
        try:
            costo_tratamiento = self.get_costo_base_servicio()*(1-self.__descuento_eps)
            if costo_tratamiento < 0:
                raise ValueError ("El costo de tratamiento no puede ser menor a cero")
            else:
                return costo_tratamiento
        except (TypeError, ValueError):
            print("No se logro calcular el costo tratamiento")
            return 0
    
    # Se usa metodo abstracto para obtener el tipo de paciente
    def get_obtener(self):
        return self.paciente
    
    def get_caracteristicas(self):
        return self.get_tipo_consulta()