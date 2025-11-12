from paciente import Paciente
# Se importa la clase paciente padre

class SistemaClinica():
    # Se crea la clase controladora sistema clinica
    def __init__(self):
        # Se crea la constructo donde se genera el atributo de lista, que ira con una lista paciente
        self.lista_paciente = []
    
    def set_agregar_paciente(self, paciente: Paciente):
        # Metodo que recibe un objeto del tipo Paciente o una subclase de Paciente
        # su función es agregar ese paciente a la lista de la clinica
        try:
            # Se crea excepción donde si no se recibe un objeto se genera un type error
            if not paciente:
                raise TypeError("Se ingreso un dato erroneo")
            self.lista_paciente.append(paciente)
        except TypeError:
            print("Ha ocurrido un error al momento de agregar el paciente")
            
    def set_generar_reporte_costos(self):
        print("--Facturación--\n")
        # Se inicializa los contadores para poder calcular el costo total
        contador_total_facturacion = 0
        contador_ingresos_tasa = 0
        # Se inicia el for para que recorra cada paciente
        for i in self.lista_paciente:
            try:
                # Se genera la excepción donde va a intentar calcular el costo final de cada paciente
                # pero si ocurre algun error imprimira que no se logor calcular el costo del paciente
                costo_final = i.set_calcular_costo_final()
                # Cada tipo de paciente tiene anteriormente una clase aplicada
                # con i indicamos el paciente de la lista y le indicamos que busque el metodo dentro de esa clase
                # Para calcular el costo final
                print(
                    f"Paciente: {i.get_nombre()}\n" 
                    f"Tipo Paciente: {i.get_tipo_paciente()}\n"
                    f"Consulta \ Dias \ Soporte: {i.get_caracteristricas_paciente()}\n"
                    f"Costo final {costo_final}\n")
                # Se genera la suma a las variables inicializadas anteriomente
                contador_total_facturacion +=  costo_final
                contador_ingresos_tasa += (i.set_calcular_costo_tratamiento() * i.TASA_ADM_CLINICA)
            except:
                print(f"No se pudo calcular el costo del paciente {i.get_nombre()}")
        
        print("------------------------------------")
        # se imprime los totales del todo los pacientes juntos
        print(f"Total Facturación Clinica: {contador_total_facturacion} \nTotal Ingresos por tasa administrativa: {contador_ingresos_tasa}")