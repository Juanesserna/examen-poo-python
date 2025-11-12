from abc import ABC, abstractmethod
# Se importa la libreria abc (abstrac class)

class Paciente(ABC):
    # se genera clase padre
    TASA_ADM_CLINICA = 0.05
    # atributo de la clase padre
    # se crea contructo donde se le solcitita ingresar nombre y identificación como string y dias hospitalización como int
    def __init__(self,nombre:str,identificacion: str, dias_hospitalizacion: int):
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__costo_base_servicio = 150000
        self._dias_hospitalizacion = dias_hospitalizacion
        # se crea atributo paciente para llamarlo en la clase controladora
        self.paciente = "Paciente normal"
        
    # Se crea metodo para obtener el atributo nombre que esta encapsulado con dos __
    def get_nombre(self):
        return self.__nombre
    
    def get_identificacion(self):
        return self.__identificacion
    
    def get_costo_base_servicio(self):
        return self.__costo_base_servicio
    
    def get_dias_hospitalizado(self):
        return self._dias_hospitalizacion
    
    def get_costo_base_servicio(self):
        return self.__costo_base_servicio
    
    # se crea metodo para mostrar la información del paciente
    def get_mostrar_informacion(self):
        return f"Los datos del paciente son:\n Nombre {self.__nombre} \n identificacion: {self.__identificacion} \n dias hospitalizado {self._dias_hospitalizacion}\n"
    
    # Se crean metodos abstractos para que sean usados por las clases hijas
    @abstractmethod
    def set_calcular_costo_tratamiento(self):
        pass
    
    # Se crea metodo en especifico para obtener el tipo de paciente
    @abstractmethod
    def get_obtener(self):
        pass
    
    # Se crea metodo en especifico para obtener la caracteristica de cada paciente
    @abstractmethod
    def get_caracteristicas(self):
        pass
    
    # Se crea metodo para obtener el valor requerido pedido en los metodos anteriores
    def get_caracteristricas_paciente(self):
        return self.get_caracteristicas()
    # Se crea metodo para obtener el valor requerido pedido en los metodos anteriores
    def get_tipo_paciente(self):
        return self.get_obtener()
    
    # Se crea metodo para calcular costo final que pagara el cliente
    def set_calcular_costo_final(self):
        # Se crea excepción donde si ocurre algun error o si se cumple el escenario del if, generara 
        # Una ejecución instantanea del except
        try:
            costo_final = self.set_calcular_costo_tratamiento() * (1+self.TASA_ADM_CLINICA)
            if costo_final < 0:
                raise ValueError("El costo final no puede ser menor a 0")
            else:
                return costo_final
        # Se indica que tipos de error haran que se ejecute el except
        except (TypeError, ValueError):
            print("No se pudo calcular el costo final, debido a que ingreso el tipo de dato invalido")
            # Se retorna cero para que cuando no se pueda calcular el costo, no se rompa el flujo
            return 0