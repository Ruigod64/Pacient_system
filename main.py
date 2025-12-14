from pacientes_clase import Paciente

pacientes = []
def agregar_paciente():
    id_paciente = input('Ingrese el ID del paciente: ')
    nombre = input('Ingrese el nombre del paciente: ').title()
    edad = int(input('Ingrese la edad del paciente: '))
    sexo = input('Ingrese el sexo del paciente: ').title()
    diagnostico = input('Ingrese el diagnostico del paciente: ').title()

    paciente = Paciente(id_paciente, nombre, edad, sexo, diagnostico)
    pacientes.append(paciente)
    print('Paciente agregado correctamente')

def mostrar_pacientes():
    if not pacientes:
        print('No hay pacientes\n')
        return

    for paciente in pacientes:
        print('-' * 30)
        paciente.mostrar_info()
        print('-' * 30)

while True:
    print('1. Agregar paciente')
    print('2. Mostrar pacientes')
    print('3. Salir')
    opcion = input('Ingrese su opcion: ')
    if opcion == '1':
        agregar_paciente()
    elif opcion == '2':
        mostrar_pacientes()
    elif opcion == '3':
        print('Saliendo del sistema')
        break
    else:
        print('Opcion invalida')
