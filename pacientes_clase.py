class Paciente:

    def __init__(self, id_paciente, nombre, edad, sexo, diagnostico):

        self.id_paciente = id_paciente
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.diagnostico = diagnostico

    def mostrar_info(self):
        print(self.id_paciente)
        print(self.nombre)
        print(self.edad)
        print(self.sexo)
        print(self.diagnostico)