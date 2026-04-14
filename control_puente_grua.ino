const int pinCarro_Izquierda = 9;
const int pinCarro_Derecha   = 3;


const int pinGancho_Subir    = 6;  
const int pinGancho_Bajar    = 5;

int velocidadCarrito = 250;  
int velocidadGancho  = 70;  

char comando;

void setup() {
  Serial.begin(9600);
  
  pinMode(pinCarro_Izquierda, OUTPUT);
  pinMode(pinCarro_Derecha, OUTPUT);
  pinMode(pinGancho_Subir, OUTPUT);
  pinMode(pinGancho_Bajar, OUTPUT);
  
  pararTodo();
}

void loop() {
  if (Serial.available() > 0) {
    comando = Serial.read();
    
    
    if (comando == 'a') { 
      analogWrite(pinCarro_Izquierda, velocidadCarrito); 
      digitalWrite(pinCarro_Derecha, LOW);
    }
    else if (comando == 'd') { 
      digitalWrite(pinCarro_Izquierda, LOW);
      analogWrite(pinCarro_Derecha, velocidadCarrito); 
    }
    

    else if (comando == 'w') { 
      analogWrite(pinGancho_Subir, velocidadGancho);   
      digitalWrite(pinGancho_Bajar, LOW);
    }
    else if (comando == 's') { 
      digitalWrite(pinGancho_Subir, LOW);
      analogWrite(pinGancho_Bajar, velocidadGancho);   
    }
    
    
    else if (comando == 'x' || comando == ' ') { 
      pararTodo();
    }
  }
}

void pararTodo() {
  
  digitalWrite(pinCarro_Izquierda, LOW);
  digitalWrite(pinCarro_Derecha, LOW);
  digitalWrite(pinGancho_Subir, LOW);
  digitalWrite(pinGancho_Bajar, LOW);
}