import sys
import serial
import time
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QPushButton, 
                             QLabel, QGridLayout, QMessageBox)
from PyQt6.QtCore import Qt, QTimer

class ControlGrua(QWidget):
    def __init__(self):
        super().__init__()
        
        self.PUERTO = 'COM7' 
        self.VELOCIDAD = 9600
        self.arduino = None

        self.init_ui()

        QTimer.singleShot(1000, self.conectar_arduino)

    def init_ui(self):
        self.setWindowTitle("CONTROL DE GRÚA - SISTEMA VISUAL")
        self.setFixedSize(450, 600)
        self.setStyleSheet("background-color: #2b2b2b;")

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(30, 30, 30, 30)

        lbl_titulo = QLabel("PANEL DE CONTROL")
        lbl_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_titulo.setStyleSheet("color: white; font-weight: bold; font-size: 24px;")
        layout.addWidget(lbl_titulo)
        
        self.lbl_estado = QLabel("Estado: Iniciando interfaz...")
        self.lbl_estado.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_estado.setStyleSheet("color: yellow; font-weight: bold; font-size: 16px;")
        layout.addWidget(self.lbl_estado)

        grid = QGridLayout()
        
        self.btn_subir = self.crear_boton("W - SUBIR", "#e67e22", "#d35400")
        self.btn_subir.clicked.connect(lambda: self.enviar_comando('w'))
        grid.addWidget(self.btn_subir, 0, 1)

        self.btn_izq = self.crear_boton("A - IZQUIERDA", "#3498db", "#2980b9")
        self.btn_izq.clicked.connect(lambda: self.enviar_comando('a'))
        grid.addWidget(self.btn_izq, 1, 0)

        self.btn_stop = self.crear_boton("ESPACIO - STOP", "#c0392b", "#e74c3c")
        self.btn_stop.clicked.connect(lambda: self.enviar_comando('x'))
        grid.addWidget(self.btn_stop, 1, 1)

        self.btn_der = self.crear_boton("D - DERECHA", "#3498db", "#2980b9")
        self.btn_der.clicked.connect(lambda: self.enviar_comando('d'))
        grid.addWidget(self.btn_der, 1, 2)

        self.btn_bajar = self.crear_boton("S - BAJAR", "#e67e22", "#d35400")
        self.btn_bajar.clicked.connect(lambda: self.enviar_comando('s'))
        grid.addWidget(self.btn_bajar, 2, 1)

        layout.addLayout(grid)
        
        self.setFocus()
        self.setLayout(layout)

    def conectar_arduino(self):
        self.lbl_estado.setText("Conectando con Arduino...")
        try:
            self.arduino = serial.Serial(self.PUERTO, self.VELOCIDAD, timeout=0.1)
            time.sleep(2) 
            self.lbl_estado.setText("🟢 CONECTADO (LISTO)")
            self.lbl_estado.setStyleSheet("color: #2ecc71; font-weight: bold; font-size: 16px;")
        except:
            self.lbl_estado.setText(f"🔴 ERROR: NO SE VE EL {self.PUERTO}")
            self.lbl_estado.setStyleSheet("color: #e74c3c; font-weight: bold; font-size: 16px;")

    def crear_boton(self, texto, c1, c2):
        boton = QPushButton(texto)
        boton.setFixedSize(110, 110)
        boton.setFocusPolicy(Qt.FocusPolicy.NoFocus) # Truco del Espacio
        boton.setStyleSheet(f"QPushButton {{ background-color: {c1}; color: white; border-radius: 15px; font-weight: bold; font-size: 14px; }} QPushButton:hover {{ background-color: {c2}; }} QPushButton:pressed {{ background-color: white; color: black; }}")
        return boton

    def keyPressEvent(self, event):
        key = event.key()
        if key == Qt.Key.Key_W:
            self.btn_subir.animateClick()
            self.enviar_comando('w')
        elif key == Qt.Key.Key_S:
            self.btn_bajar.animateClick()
            self.enviar_comando('s')
        elif key == Qt.Key.Key_A:
            self.btn_izq.animateClick()
            self.enviar_comando('a')
        elif key == Qt.Key.Key_D:
            self.btn_der.animateClick()
            self.enviar_comando('d')
        elif key == Qt.Key.Key_Space:
            self.btn_stop.animateClick()
            self.enviar_comando('x')

    def enviar_comando(self, comando):
        if self.arduino and self.arduino.isOpen():
            try:
                self.arduino.write(comando.encode())
            except:
                self.lbl_estado.setText("⚠️ Error de Envío")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = ControlGrua()
    ventana.show()
    sys.exit(app.exec()) 