from EJS.class3 import Profesor
from EJS.class2 import Alumno

class Exalumno(Alumno,Profesor):
  def __init__(self):
    super().__init__()
    self.titulo=""

  def leerDatosExalumno(self):
    self.titulo = input("Titulo: ")

  def mostrarDatosExalumno(self):
    print(self.titulo)