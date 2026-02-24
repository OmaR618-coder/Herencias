from EJS.class1 import Persona
from EJS.class2 import Alumno
from EJS.class3 import Profesor
from EJS.class4 import Exalumno

def main():
#BLOQUE PRINCIPAL
    exalumno = Exalumno()
    exalumno.leerDatosPersona()
    exalumno.leerDatosAlumno()
    exalumno.leerDatosProfesor()
    exalumno.leerDatosExalumno()

    exalumno.mostrarDatosPersona()
    exalumno.mostrarDatosAlumno()
    exalumno.mostrarDatosProfesor()
    exalumno.mostrarDatosExalumno()

if __name__ == "__main__":
    main()