from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora
class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/ventana_calculadora.ui",self)
        self.show()
        #llamar al metodo boton sumar 
        self.boton_sumar.clicked.connect(self.botonsumarclick)
    def botonsumarclick(self):
        #enlazar las propiedades con los componentes
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        #llamar clase calculadora para realizar suma
        cal = Calculadora(num1,num2)
        #llamar al metodo
        cal.calcularsuma()
        #enviar resultado de la propiedad hacia la etiqueta
        self.label_resultado.setText(str(cal.resultado))