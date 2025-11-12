from paciente_general import Paciente_general
from paciente_uci import PacienteUCI
from paciente_urgencias import PacienteUrgencias
from sistema_clinica import SistemaClinica

def main():
    sistema = SistemaClinica()

    paciente1 = Paciente_general("Juan Esteban Serna", "CC1010100", 8, "Medicina General")
    paciente2 = PacienteUrgencias("Esteban Serna", "TI202020", 2, 3)
    paciente3 = PacienteUCI("Carolina Díaz", "PP1000000", 5, True)

    sistema.set_agregar_paciente(paciente1)
    sistema.set_agregar_paciente(paciente2)
    sistema.set_agregar_paciente(paciente3)

    sistema.set_generar_reporte_costos()

if __name__ == "__main__": #Solo corre este archivo este archivo es el programa principal y no el importado
    main()