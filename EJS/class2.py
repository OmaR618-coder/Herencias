from EJS.class1 import Persona

class Alumno(Persona):

      def __init__(self):
        super().__init__()
        self.cuenta=""

      def leerDatosAlumno(self):
        self.cuenta = input("Cuenta:")
        self.nombre = input("Nombre:")
        self.apellidos = input("Apellidos:")

      def mostrarDatosAlumno(self):
        print(self.cuenta)