/* =====================================================================
 *  EXAMEN 1 2026-1  -  Arquitectura de Computadores y Sistemas Embebidos
 *  PARTE 2: ejercicios 6 a 15 integrados en UN SOLO circuito (Tinkercad)
 *
 *  Un DIP switch de 4 posiciones elige el ejercicio que se ejecuta.
 *  Interruptor en ON = bit en 1.   MODO = SW1*1 + SW2*2 + SW3*4 + SW4*8
 *
 *  MODO | SW4 SW3 SW2 SW1 | EJERCICIO
 *  -----+-----------------+----------------------------------------------
 *    0  |  0   0   0   0  | Menu de ayuda (lista de modos)
 *    1  |  0   0   0   1  | Ej 6 / Ej 13 - Temperatura corporal (LM35/TMP36)
 *    2  |  0   0   1   0  | Ej 7  - Monitor de pulso cardiaco (BPM)
 *    3  |  0   0   1   1  | Ej 8  - Monitor de respiracion (RPM)
 *    4  |  0   1   0   0  | Ej 9  - Monitoreo multiple (temp + pulso)
 *    5  |  0   1   0   1  | Ej 10 - Sistema de alerta con LED rojo/verde
 *    6  |  0   1   1   0  | Ej 11 - LED por PWM (sube/baja brillo)
 *    7  |  0   1   1   1  | Ej 11.1 - Dimmer con potenciometro (map)
 *    8  |  1   0   0   0  | Ej 11.2 - Horno: "PWM,segundos" por Serial
 *    9  |  1   0   0   1  | Ej 12 - PWM con ciclos for (0..255..0)
 *   10  |  1   0   1   0  | Ej 14 - LED RGB tabla de colores
 *   11  |  1   0   1   1  | Ej 14.1 - LED RGB "R,G,B" por Serial
 *   12  |  1   1   0   0  | Ej 14.2 - LED RGB con pulsadores S1/S2
 *   13  |  1   1   0   1  | Ej 15 - Motor: velocidad 0..5 por Serial
 *   14  |  1   1   1   0  | Ej 15.1 - Ventilador controlado con potenciometro
 *   15  |  1   1   1   1  | Ej 15.2 - Licuadora con pulsadores S1/S2
 *
 *  El codigo esta organizado con clases (POO) reutilizables:
 *    SelectorDIP, Boton, SensorTemperatura, SensorFrecuencia (pulso y
 *    respiracion), EvaluadorPaciente, LedRGB, Motor, LectorLinea.
 *  Todo el loop es NO bloqueante (millis) para poder cambiar de ejercicio
 *  en cualquier momento moviendo el DIP switch.
 * ===================================================================== */

// ----------------------------- CONFIGURACION -----------------------------
#ifndef SENSOR_ES_LM35
#define SENSOR_ES_LM35       0  // 0 = TMP36 (el que trae Tinkercad) | 1 = LM35 real
#endif
#ifndef PULSO_POR_DETECCION
#define PULSO_POR_DETECCION  0  // 0 = potenciometro -> BPM directo | 1 = detecta latidos (generador de funciones)
#endif
#ifndef RESP_POR_DETECCION
#define RESP_POR_DETECCION   0  // 0 = potenciometro -> RPM directo | 1 = detecta ciclos de respiracion
#endif
#ifndef RGB_ANODO_COMUN
#define RGB_ANODO_COMUN      0  // 0 = catodo comun (Tinkercad por defecto) | 1 = anodo comun (como el PDF)
#endif

const unsigned long INTERVALO_REPORTE_MS = 1000;  // cada cuanto se imprime en el Monitor Serial
const unsigned long ESTABILIDAD_DIP_MS   = 300;   // el DIP debe quedarse quieto este tiempo para cambiar de modo

// --------------------------------- PINES ---------------------------------
const byte PIN_TEMP      = A0;  // Sensor de temperatura (Vout)
const byte PIN_PULSO     = A1;  // Potenciometro (o generador) que simula el sensor de pulso
const byte PIN_RESP      = A2;  // Potenciometro (o generador) que simula la respiracion
const byte PIN_POT       = A3;  // Potenciometro de uso general (dimmer / ventilador)
const byte PIN_S1        = 2;   // Pulsador S1 (a GND, usa INPUT_PULLUP)
const byte PIN_MOTOR     = 3;   // PWM -> resistencia 1k -> base del transistor NPN
const byte PIN_S2        = 4;   // Pulsador S2 (a GND, usa INPUT_PULLUP)
const byte PIN_LED_PWM   = 6;   // LED amarillo (ejercicios 11 y 12)
const byte PIN_LED_ROJO  = 7;   // LED rojo de alerta (ejercicio 10)
const byte PIN_LED_VERDE = 8;   // LED verde de estado normal (ejercicio 10)
const byte PIN_RGB_R     = 9;   // LED RGB - rojo  (PWM)
const byte PIN_RGB_G     = 10;  // LED RGB - verde (PWM)
const byte PIN_RGB_B     = 11;  // LED RGB - azul  (PWM)
const byte PINES_DIP[4]  = {5, 12, A4, A5};  // SW1 (bit0), SW2 (bit1), SW3 (bit2), SW4 (bit3)

// =========================================================================
//                                  CLASES
// =========================================================================

// ---- Lee un DIP switch de N posiciones y lo convierte en un numero binario ----
class SelectorDIP {
  const byte* pines;
  byte cantidad;
public:
  SelectorDIP(const byte* p, byte n) : pines(p), cantidad(n) {}
  void begin() {
    for (byte i = 0; i < cantidad; i++) pinMode(pines[i], INPUT_PULLUP);
  }
  // Con INPUT_PULLUP: interruptor cerrado (ON) -> LOW -> bit = 1
  byte leer() const {
    byte valor = 0;
    for (byte i = 0; i < cantidad; i++) {
      if (digitalRead(pines[i]) == LOW) valor |= (1 << i);
    }
    return valor;
  }
};

// ---- Pulsador con antirrebote por software ----
class Boton {
  byte pin;
  bool estable, ultimaLectura, flanco;
  unsigned long tCambio;
  static const unsigned long REBOTE_MS = 30;
public:
  Boton(byte p) : pin(p), estable(HIGH), ultimaLectura(HIGH), flanco(false), tCambio(0) {}
  void begin() {
    pinMode(pin, INPUT_PULLUP);
    estable = ultimaLectura = digitalRead(pin);
  }
  void actualizar() {
    bool lectura = digitalRead(pin);
    if (lectura != ultimaLectura) { ultimaLectura = lectura; tCambio = millis(); }
    if (millis() - tCambio >= REBOTE_MS && lectura != estable) {
      estable = lectura;
      if (estable == LOW) flanco = true;  // se acaba de presionar
    }
  }
  bool fuePresionado() { actualizar(); bool f = flanco; flanco = false; return f; }  // una vez por pulsacion
  bool estaPresionado() { actualizar(); return estable == LOW; }                    // mientras se mantiene
  void reiniciar() { flanco = false; }
};

// ---- Sensor de temperatura analogico (LM35 o TMP36) ----
class SensorTemperatura {
  byte pin;
  bool esLM35;
public:
  SensorTemperatura(byte p, bool lm35) : pin(p), esLM35(lm35) {}
  int leerADC() const {                       // promedio de 8 lecturas para quitar ruido
    long suma = 0;
    for (byte i = 0; i < 8; i++) suma += analogRead(pin);
    return (int)(suma / 8);
  }
  static float adcAVoltaje(int adc) { return adc * 5.0 / 1024.0; }  // ADC de 10 bits, Vref = 5 V
  float voltajeACelsius(float v) const {
    // LM35: 10 mV/°C sin offset | TMP36: 10 mV/°C con offset de 0.5 V
    return esLM35 ? v * 100.0 : (v - 0.5) * 100.0;
  }
  float leerCelsius() const { return voltajeACelsius(adcAVoltaje(leerADC())); }
};

// ---- Sensor de frecuencia (sirve para pulso cardiaco y para respiracion) ----
// Modo directo:    la posicion del potenciometro se escala a "eventos por minuto".
// Modo deteccion:  detecta cada ciclo de la senal (cruce de umbral con histeresis),
//                  mide el periodo entre ciclos y calcula 60000 / periodo.
class SensorFrecuencia {
  byte pin;
  bool porDeteccion;
  int minPM, maxPM;             // rango valido en "por minuto"
  int umbralAlto, umbralBajo;   // histeresis para detectar ciclos
  bool arriba;
  unsigned long tUltimo;
  float periodoMs;
public:
  SensorFrecuencia(byte p, bool deteccion, int minimo, int maximo)
    : pin(p), porDeteccion(deteccion), minPM(minimo), maxPM(maximo),
      umbralAlto(600), umbralBajo(400), arriba(false), tUltimo(0), periodoMs(0) {}

  int leerADC() const { return analogRead(pin); }
  bool usaDeteccion() const { return porDeteccion; }

  void actualizar() {             // llamar en CADA vuelta del loop (modo deteccion)
    if (!porDeteccion) return;
    int v = analogRead(pin);
    unsigned long ahora = millis();
    if (!arriba && v > umbralAlto) {          // flanco de subida = un latido / una inspiracion
      arriba = true;
      if (tUltimo != 0) {
        unsigned long p = ahora - tUltimo;
        unsigned long pMin = 60000UL / maxPM, pMax = 60000UL / minPM;
        if (p >= pMin && p <= pMax)            // descarta periodos imposibles (ruido)
          periodoMs = (periodoMs == 0) ? p : 0.7 * periodoMs + 0.3 * p;  // promedio movil
      }
      tUltimo = ahora;
    } else if (arriba && v < umbralBajo) {
      arriba = false;
    }
    if (tUltimo != 0 && ahora - tUltimo > 2UL * 60000UL / minPM) periodoMs = 0;  // sin senal
  }

  int porMinuto() const {
    if (porDeteccion) return periodoMs > 0 ? (int)(60000.0 / periodoMs + 0.5) : 0;
    return map(analogRead(pin), 0, 1023, minPM, maxPM);
  }

  void reiniciar() { arriba = false; tUltimo = 0; periodoMs = 0; }
};

// ---- Reglas clinicas: NORMAL / ALERTA / CRITICO ----
enum Estado { NORMAL = 0, ALERTA = 1, CRITICO = 2 };

class EvaluadorPaciente {
public:
  static Estado temperatura(float t) {
    if (t < 35.0 || t >= 39.5) return CRITICO;     // hipotermia / fiebre alta
    if (t < 35.5 || t > 37.5) return ALERTA;       // febricula-fiebre / temperatura baja
    return NORMAL;
  }
  static Estado pulso(int bpm) {
    if (bpm < 40 || bpm > 140) return CRITICO;
    if (bpm < 60 || bpm > 100) return ALERTA;      // bradicardia / taquicardia
    return NORMAL;
  }
  static Estado respiracion(int rpm) {
    if (rpm < 8 || rpm > 30) return CRITICO;
    if (rpm < 12 || rpm > 25) return ALERTA;       // bradipnea / taquipnea
    return NORMAL;
  }
  // Estado general = el peor de todos; dos o mas alertas simultaneas = CRITICO
  static Estado combinar(const Estado* estados, byte n) {
    Estado peor = NORMAL;
    byte alertas = 0;
    for (byte i = 0; i < n; i++) {
      if (estados[i] > peor) peor = estados[i];
      if (estados[i] == ALERTA) alertas++;
    }
    if (alertas >= 2) peor = CRITICO;
    return peor;
  }
  static const __FlashStringHelper* nombre(Estado e) {
    if (e == CRITICO) return F("CRITICO");
    if (e == ALERTA)  return F("ALERTA");
    return F("NORMAL");
  }
};

// ---- LED RGB con 3 salidas PWM ----
class LedRGB {
  byte pR, pG, pB;
  bool anodoComun;
  byte escribir(byte v) const { return anodoComun ? 255 - v : v; }  // anodo comun invierte la logica
public:
  LedRGB(byte r, byte g, byte b, bool anodo) : pR(r), pG(g), pB(b), anodoComun(anodo) {}
  void begin() { pinMode(pR, OUTPUT); pinMode(pG, OUTPUT); pinMode(pB, OUTPUT); apagar(); }
  void color(byte r, byte g, byte b) {
    analogWrite(pR, escribir(r));
    analogWrite(pG, escribir(g));
    analogWrite(pB, escribir(b));
  }
  void apagar() { color(0, 0, 0); }
};

// ---- Motor DC controlado por PWM a traves de un transistor NPN ----
class Motor {
  byte pin;
  byte pwmActual;
public:
  Motor(byte p) : pin(p), pwmActual(0) {}
  void begin() { pinMode(pin, OUTPUT); detener(); }
  void velocidad(byte pwm) { pwmActual = pwm; analogWrite(pin, pwm); }
  void detener() { velocidad(0); }
  byte pwm() const { return pwmActual; }
};

// ---- Lee una linea del Monitor Serial sin bloquear el programa ----
// La linea termina con Enter (\n o \r) o tras 150 ms sin recibir caracteres
// (asi funciona tambien en Tinkercad, que a veces no envia salto de linea).
class LectorLinea {
  char buf[24];
  byte n;
  unsigned long tUltimo;
public:
  LectorLinea() : n(0), tUltimo(0) { buf[0] = 0; }
  bool disponible() {
    while (Serial.available() > 0) {
      char c = (char)Serial.read();
      tUltimo = millis();
      if (c == '\n' || c == '\r') {
        if (n > 0) { buf[n] = 0; n = 0; return true; }
        continue;
      }
      if (n < sizeof(buf) - 1) buf[n++] = c;
    }
    if (n > 0 && millis() - tUltimo > 150) { buf[n] = 0; n = 0; return true; }
    return false;
  }
  const char* linea() const { return buf; }
  void limpiar() { n = 0; buf[0] = 0; while (Serial.available() > 0) Serial.read(); }
};

// =========================================================================
//                         FUNCIONES REUTILIZABLES
// =========================================================================

// Convierte "180,3" o "255, 0, 0" en enteros. Devuelve cuantos numeros leyo
// o 255 si el texto no es valido (letras, simbolos, demasiados valores...).
byte parsearEnteros(const char* s, int* valores, byte maximo) {
  byte cuenta = 0;
  while (true) {
    while (*s == ' ') s++;
    if (*s == 0) break;
    if (!isdigit(*s) && *s != '-') return 255;
    char* fin;
    long v = strtol(s, &fin, 10);
    if (fin == s || cuenta >= maximo) return 255;
    valores[cuenta++] = (int)v;
    s = fin;
    while (*s == ' ') s++;
    if (*s == ',') s++;
    else if (*s != 0) return 255;
  }
  return cuenta;
}

bool enRango(int v, int minimo, int maximo) { return v >= minimo && v <= maximo; }

// Devuelve true cada 'ms' milisegundos (temporizador no bloqueante)
bool cadaIntervalo(unsigned long& tAnterior, unsigned long ms) {
  unsigned long ahora = millis();
  if (ahora - tAnterior >= ms) { tAnterior = ahora; return true; }
  return false;
}

void imprimirPorcentaje(byte pwm) {
  Serial.print(F(" ("));
  Serial.print((pwm * 100UL) / 255);
  Serial.print(F("%)"));
}

// =========================================================================
//                        OBJETOS Y ESTADO GLOBAL
// =========================================================================
SelectorDIP       dip(PINES_DIP, 4);
Boton             s1(PIN_S1), s2(PIN_S2);
SensorTemperatura sensorTemp(PIN_TEMP, SENSOR_ES_LM35);
SensorFrecuencia  sensorPulso(PIN_PULSO, PULSO_POR_DETECCION, 30, 200);  // BPM
SensorFrecuencia  sensorResp(PIN_RESP, RESP_POR_DETECCION, 4, 40);       // RPM
LedRGB            rgb(PIN_RGB_R, PIN_RGB_G, PIN_RGB_B, RGB_ANODO_COMUN);
Motor             motor(PIN_MOTOR);
LectorLinea       lector;

byte modoActual = 255, modoCandidato = 255;
unsigned long tCandidato = 0, tReporte = 0, tAccion = 0;

// Variables de los distintos ejercicios (se reinician al cambiar de modo)
int  brillo = 0, variacion = 5;         // Ej 11
bool hornoActivo = false;                // Ej 11.2
unsigned long tFinHorno = 0;
byte indiceColor = 0;                    // Ej 14
byte colorSel = 0, valoresRGB[3];        // Ej 14.2
int  pulsosS1 = 0;                       // Ej 14.2 y 15.2
byte velocidadSel = 0;                   // Ej 15.2
bool licuadoraGirando = false;
Estado estadoPaciente = NORMAL;          // Ej 10

// =========================================================================
//                          CAMBIO DE MODO / MENU
// =========================================================================
void apagarSalidas() {
  analogWrite(PIN_LED_PWM, 0);
  digitalWrite(PIN_LED_ROJO, LOW);
  digitalWrite(PIN_LED_VERDE, LOW);
  rgb.apagar();
  motor.detener();
}

const __FlashStringHelper* tituloModo(byte m) {
  switch (m) {
    case 0:  return F("MENU DE AYUDA");
    case 1:  return F("Ej 6/13 - Temperatura corporal");
    case 2:  return F("Ej 7 - Monitor de pulso cardiaco");
    case 3:  return F("Ej 8 - Monitor de respiracion");
    case 4:  return F("Ej 9 - Monitoreo multiple (temp + pulso)");
    case 5:  return F("Ej 10 - Alerta con LED rojo/verde");
    case 6:  return F("Ej 11 - LED por PWM (fade)");
    case 7:  return F("Ej 11.1 - Dimmer con potenciometro");
    case 8:  return F("Ej 11.2 - Horno (PWM,segundos por Serial)");
    case 9:  return F("Ej 12 - PWM con ciclos for");
    case 10: return F("Ej 14 - LED RGB tabla de colores");
    case 11: return F("Ej 14.1 - LED RGB R,G,B por Serial");
    case 12: return F("Ej 14.2 - LED RGB con pulsadores");
    case 13: return F("Ej 15 - Motor velocidad 0..5 por Serial");
    case 14: return F("Ej 15.1 - Ventilador con potenciometro");
    default: return F("Ej 15.2 - Licuadora con pulsadores");
  }
}

void imprimirMenu() {
  Serial.println(F("Mueva el DIP switch (SW1=1, SW2=2, SW3=4, SW4=8):"));
  for (byte m = 0; m < 16; m++) {
    Serial.print(F("  "));
    for (int b = 3; b >= 0; b--) Serial.print((m >> b) & 1);
    Serial.print(F(" = "));
    if (m < 10) Serial.print(' ');
    Serial.print(m);
    Serial.print(F(" -> "));
    Serial.println(tituloModo(m));
  }
}

void imprimirInstrucciones(byte m) {
  switch (m) {
    case 8:  Serial.println(F("Escriba temperatura(0-255),tiempo(1-10). Ej: 180,3")); break;
    case 11: Serial.println(F("Escriba R,G,B (0-255). Ej: 255,0,0  153,255,0  0,102,255")); break;
    case 12: Serial.println(F("S1 = cambia color (Rojo/Verde/Azul). Mantener S2 = sube su valor cada 100 ms")); break;
    case 13: Serial.println(F("Escriba un numero de 0 a 5 para la velocidad del motor")); break;
    case 15: Serial.println(F("S1 = elegir velocidad 0..9. S2 = arrancar / detener")); break;
    default: break;
  }
}

void cambiarModo(byte m) {
  apagarSalidas();
  modoActual = m;
  // reinicio de variables de cada ejercicio
  brillo = 0; variacion = 5;
  hornoActivo = false;
  indiceColor = 0;
  colorSel = 0; valoresRGB[0] = valoresRGB[1] = valoresRGB[2] = 0;
  pulsosS1 = 0; velocidadSel = 0; licuadoraGirando = false;
  estadoPaciente = NORMAL;
  sensorPulso.reiniciar(); sensorResp.reiniciar();
  s1.reiniciar(); s2.reiniciar();
  lector.limpiar();
  tReporte = millis() - INTERVALO_REPORTE_MS;   // el primer reporte sale de inmediato
  tAccion = millis();

  Serial.println();
  Serial.println(F("========================================"));
  Serial.print(F("MODO "));
  Serial.print(m);
  Serial.print(F(": "));
  Serial.println(tituloModo(m));
  Serial.println(F("========================================"));
  if (m == 0) imprimirMenu();
  imprimirInstrucciones(m);
}

// Cambia de modo solo si el DIP se queda estable ESTABILIDAD_DIP_MS
// (mientras se mueven los interruptores uno a uno no salta a modos intermedios)
void gestionarSelector() {
  byte lectura = dip.leer();
  if (lectura != modoCandidato) {
    modoCandidato = lectura;
    tCandidato = millis();
  } else if (lectura != modoActual && millis() - tCandidato >= ESTABILIDAD_DIP_MS) {
    cambiarModo(lectura);
  }
}

// =========================================================================
//                       EJERCICIOS 6 A 10 (BIOMEDICOS)
// =========================================================================

// Ej 6 (y Ej 13): leer sensor -> voltaje -> °C -> Monitor Serial; > 38 °C = ALERTA FIEBRE
void ejercicioTemperatura() {
  if (!cadaIntervalo(tReporte, INTERVALO_REPORTE_MS)) return;
  int adc = sensorTemp.leerADC();
  float voltaje = SensorTemperatura::adcAVoltaje(adc);
  float celsius = sensorTemp.voltajeACelsius(voltaje);

  Serial.print(F("Valor del sensor: "));  Serial.print(adc);
  Serial.print(F(" | Voltaje: "));        Serial.print(voltaje, 3);
  Serial.print(F(" V | Temperatura: "));  Serial.print(celsius, 1);
  Serial.println(F(" C"));

  if (celsius > 38.0) {
    Serial.println(F("   >>> ALERTA FIEBRE <<<"));
    digitalWrite(PIN_LED_ROJO, HIGH);
  } else {
    if (celsius < 35.0) Serial.println(F("   >>> ALERTA HIPOTERMIA <<<"));
    digitalWrite(PIN_LED_ROJO, celsius < 35.0 ? HIGH : LOW);
  }
}

const __FlashStringHelper* clasificarPulso(int bpm) {
  if (bpm < 60) return F("Bajo");
  if (bpm > 100) return F("Alto");
  return F("Normal");
}

// Ej 7: senal analogica -> BPM -> Normal / Alto / Bajo
void ejercicioPulso() {
  sensorPulso.actualizar();
  if (!cadaIntervalo(tReporte, INTERVALO_REPORTE_MS)) return;
  int bpm = sensorPulso.porMinuto();
  Serial.print(F("Senal ADC: "));  Serial.print(sensorPulso.leerADC());
  Serial.print(F(" | BPM: "));     Serial.print(bpm);
  Serial.print(F(" | Estado: "));  Serial.println(clasificarPulso(bpm));
}

// Ej 8: senal del potenciometro -> respiraciones por minuto; > 25 RPM = alerta
void ejercicioRespiracion() {
  sensorResp.actualizar();
  if (!cadaIntervalo(tReporte, INTERVALO_REPORTE_MS)) return;
  int rpm = sensorResp.porMinuto();
  Serial.print(F("Senal ADC: "));  Serial.print(sensorResp.leerADC());
  Serial.print(F(" | Respiraciones por minuto: "));  Serial.println(rpm);
  if (rpm > 25)      Serial.println(F("   >>> ALERTA: respiracion acelerada (taquipnea) <<<"));
  else if (rpm < 12) Serial.println(F("   Aviso: respiracion lenta (bradipnea)"));
}

// Ej 9: temperatura + pulso -> estado general del paciente
void ejercicioMonitoreoMultiple() {
  sensorPulso.actualizar();
  if (!cadaIntervalo(tReporte, INTERVALO_REPORTE_MS)) return;
  float t = sensorTemp.leerCelsius();
  int bpm = sensorPulso.porMinuto();
  Estado e[2] = { EvaluadorPaciente::temperatura(t), EvaluadorPaciente::pulso(bpm) };
  Estado general = EvaluadorPaciente::combinar(e, 2);

  Serial.print(F("Temperatura: ")); Serial.print(t, 1); Serial.print(F(" C ["));
  Serial.print(EvaluadorPaciente::nombre(e[0]));
  Serial.print(F("] | Pulso: ")); Serial.print(bpm); Serial.print(F(" BPM ["));
  Serial.print(EvaluadorPaciente::nombre(e[1]));
  Serial.print(F("] | Estado general del paciente: "));
  Serial.println(EvaluadorPaciente::nombre(general));
}

// Ej 10: sensores anteriores (temp + pulso + respiracion) -> LED rojo / verde
void ejercicioAlertaLED() {
  sensorPulso.actualizar();
  sensorResp.actualizar();

  if (cadaIntervalo(tReporte, INTERVALO_REPORTE_MS)) {
    float t = sensorTemp.leerCelsius();                 // analogRead dentro de la clase
    int bpm = sensorPulso.porMinuto();
    int rpm = sensorResp.porMinuto();
    Estado e[3] = { EvaluadorPaciente::temperatura(t),
                    EvaluadorPaciente::pulso(bpm),
                    EvaluadorPaciente::respiracion(rpm) };
    estadoPaciente = EvaluadorPaciente::combinar(e, 3);

    Serial.print(F("T=")); Serial.print(t, 1);
    Serial.print(F("C  Pulso=")); Serial.print(bpm);
    Serial.print(F("  Resp=")); Serial.print(rpm);
    Serial.print(F("  -> ")); Serial.print(EvaluadorPaciente::nombre(estadoPaciente));
    if (estadoPaciente == CRITICO)     Serial.println(F("  (LED ROJO encendido)"));
    else if (estadoPaciente == NORMAL) Serial.println(F("  (LED VERDE encendido)"));
    else                               Serial.println(F("  (LED ROJO parpadeando)"));
  }

  // Salidas digitales segun el estado (if + digitalWrite)
  if (estadoPaciente == CRITICO) {
    digitalWrite(PIN_LED_ROJO, HIGH);
    digitalWrite(PIN_LED_VERDE, LOW);
  } else if (estadoPaciente == NORMAL) {
    digitalWrite(PIN_LED_ROJO, LOW);
    digitalWrite(PIN_LED_VERDE, HIGH);
  } else {  // ALERTA: rojo parpadea a 2 Hz
    digitalWrite(PIN_LED_ROJO, (millis() / 250) % 2 ? HIGH : LOW);
    digitalWrite(PIN_LED_VERDE, LOW);
  }
}

// =========================================================================
//                         EJERCICIOS 11 Y 12 (PWM)
// =========================================================================

// Ej 11: brillo sube de 5 en 5 hasta 255 y luego baja (cada 30 ms)
void ejercicioFadePWM() {
  if (cadaIntervalo(tAccion, 30)) {
    analogWrite(PIN_LED_PWM, brillo);
    brillo += variacion;
    if (brillo <= 0 || brillo >= 255) {
      brillo = constrain(brillo, 0, 255);
      variacion = -variacion;
    }
  }
  if (cadaIntervalo(tReporte, 500)) {
    Serial.print(F("Brillo PWM: ")); Serial.print(brillo);
    imprimirPorcentaje(brillo);
    Serial.println();
  }
}

// Ej 11.1: potenciometro (0..1023) -> map -> PWM (0..255)
void ejercicioDimmer() {
  int lectura = analogRead(PIN_POT);
  byte pwm = map(lectura, 0, 1023, 0, 255);
  analogWrite(PIN_LED_PWM, pwm);
  if (cadaIntervalo(tReporte, 500)) {
    Serial.print(F("Potenciometro: ")); Serial.print(lectura);
    Serial.print(F(" -> PWM: ")); Serial.print(pwm);
    imprimirPorcentaje(pwm);
    Serial.println();
  }
}

// Ej 11.2: "temperatura,tiempo" -> LED con ese PWM durante ese tiempo
void ejercicioHorno() {
  if (lector.disponible()) {
    int v[2];
    byte n = parsearEnteros(lector.linea(), v, 2);
    if (n != 2) {
      Serial.print(F("Entrada invalida: \"")); Serial.print(lector.linea());
      Serial.println(F("\". Formato: temperatura,tiempo  (ej: 180,3)"));
    } else if (!enRango(v[0], 0, 255) || !enRango(v[1], 1, 10)) {
      Serial.println(F("Fuera de rango: temperatura 0-255 y tiempo 1-10 s"));
    } else {
      analogWrite(PIN_LED_PWM, v[0]);
      tFinHorno = millis() + (unsigned long)v[1] * 1000UL;
      hornoActivo = true;
      Serial.print(F("Horneando: LED con PWM de ")); Serial.print(v[0]);
      Serial.print(F(" durante ")); Serial.print(v[1]); Serial.println(F(" segundos"));
    }
  }
  if (hornoActivo && (long)(millis() - tFinHorno) >= 0) {
    analogWrite(PIN_LED_PWM, 0);
    hornoActivo = false;
    Serial.println(F("Pan listo! Horno apagado."));
  }
}

// Ej 12: exactamente la logica del PDF (for de subida y for de bajada)
// pero revisando el DIP en cada paso para poder salir del ejercicio.
void ejercicioPWMFor() {
  int i;
  Serial.println(F("Subiendo intensidad 1 -> 254"));
  for (i = 1; i < 255; i++) {
    analogWrite(PIN_LED_PWM, i);
    delay(5);
    if (dip.leer() != modoActual) { analogWrite(PIN_LED_PWM, 0); return; }
  }
  Serial.println(F("Bajando intensidad 255 -> 1"));
  for (i = 255; i > 0; i--) {
    analogWrite(PIN_LED_PWM, i);
    delay(5);
    if (dip.leer() != modoActual) { analogWrite(PIN_LED_PWM, 0); return; }
  }
}

// =========================================================================
//                          EJERCICIO 14 (LED RGB)
// =========================================================================
struct ColorNombrado { byte r, g, b; const char* nombre; };
const ColorNombrado TABLA_COLORES[] = {
  {255,   0,   0, "Rojo"},
  {  0, 255,   0, "Verde"},
  {  0,   0, 255, "Azul"},
  {255, 255, 255, "Blanco"},
  {255,   0, 255, "Magenta"},
  {255, 128,   0, "Naranja"},
};
const byte NUM_COLORES = sizeof(TABLA_COLORES) / sizeof(TABLA_COLORES[0]);

// Ej 14: recorre la tabla de colores cada segundo
void ejercicioTablaColores() {
  if (cadaIntervalo(tAccion, 1000) || indiceColor == 0) {
    const ColorNombrado& c = TABLA_COLORES[indiceColor % NUM_COLORES];
    rgb.color(c.r, c.g, c.b);
    Serial.print(F("color(")); Serial.print(c.r); Serial.print(',');
    Serial.print(c.g); Serial.print(','); Serial.print(c.b);
    Serial.print(F(") -> ")); Serial.println(c.nombre);
    indiceColor = (indiceColor % NUM_COLORES) + 1;   // 1..NUM_COLORES (0 = primera vez)
  }
}

// Ej 14.1: "R,G,B" por Serial
void ejercicioRGBSerial() {
  if (!lector.disponible()) return;
  int v[3];
  byte n = parsearEnteros(lector.linea(), v, 3);
  if (n != 3) {
    Serial.print(F("Entrada invalida: \"")); Serial.print(lector.linea());
    Serial.println(F("\". Formato: R,G,B (ej: 255,0,0)"));
  } else if (!enRango(v[0], 0, 255) || !enRango(v[1], 0, 255) || !enRango(v[2], 0, 255)) {
    Serial.println(F("Cada componente debe estar entre 0 y 255"));
  } else {
    rgb.color(v[0], v[1], v[2]);
    Serial.print(F("LED RGB -> R=")); Serial.print(v[0]);
    Serial.print(F(" G=")); Serial.print(v[1]);
    Serial.print(F(" B=")); Serial.println(v[2]);
  }
}

// Ej 14.2: S1 elige color, mantener S2 incrementa su valor cada 100 ms
void ejercicioRGBPulsadores() {
  static const char* const NOMBRES[3] = {"Rojo", "Verde", "Azul"};
  if (s1.fuePresionado()) {
    pulsosS1++;
    colorSel = (pulsosS1 - 1) % 3;       // Pulso 1 -> Rojo, 2 -> Verde, 3 -> Azul, 4 -> Rojo...
    Serial.print(F("Pulso ")); Serial.print(pulsosS1);
    Serial.print(F(" -> ")); Serial.println(NOMBRES[colorSel]);
  }
  if (pulsosS1 > 0 && s2.estaPresionado() && cadaIntervalo(tAccion, 100)) {
    Serial.print(NOMBRES[colorSel]); Serial.print(' ');
    Serial.println(valoresRGB[colorSel]);
    rgb.color(valoresRGB[0], valoresRGB[1], valoresRGB[2]);
    valoresRGB[colorSel]++;               // byte: despues de 255 vuelve a 0
  }
}

// =========================================================================
//                          EJERCICIO 15 (MOTOR DC)
// =========================================================================

// Ej 15: caracter '0'..'5' -> map -> PWM del motor
void ejercicioMotorSerial() {
  if (!lector.disponible()) return;
  const char* s = lector.linea();
  char a = s[0];
  if (s[1] == 0 && a >= '0' && a <= '5') {
    int velocidad = map(a, '0', '5', 0, 255);
    motor.velocidad(velocidad);
    Serial.print(F("El motor esta girando a la velocidad ")); Serial.print(a);
    Serial.print(F("  (PWM ")); Serial.print(velocidad); Serial.println(')');
  } else {
    Serial.print(F("Velocidad invalida: ")); Serial.println(s);
  }
}

// Ej 15.1: el director mueve el potenciometro y el ventilador cambia de velocidad
void ejercicioVentilador() {
  byte pwm = map(analogRead(PIN_POT), 0, 1023, 0, 255);
  motor.velocidad(pwm);
  if (cadaIntervalo(tReporte, 500)) {
    Serial.print(F("Ventilador PWM: ")); Serial.print(pwm);
    imprimirPorcentaje(pwm);
    Serial.println();
  }
}

// Ej 15.2: licuadora de 10 velocidades (0..9)
void ejercicioLicuadora() {
  if (s1.fuePresionado()) {
    velocidadSel = pulsosS1 % 10;         // Pulso 1 -> Vel 0, Pulso 2 -> Vel 1, ...
    pulsosS1++;
    Serial.print(F("Pulso ")); Serial.print(pulsosS1);
    Serial.print(F(" -> Velocidad ")); Serial.println(velocidadSel);
    if (licuadoraGirando) motor.velocidad(map(velocidadSel, 0, 9, 0, 255));
  }
  if (s2.fuePresionado()) {
    licuadoraGirando = !licuadoraGirando;
    if (licuadoraGirando) {
      motor.velocidad(map(velocidadSel, 0, 9, 0, 255));
      Serial.print(F("Licuadora girando a la velocidad ")); Serial.println(velocidadSel);
    } else {
      motor.detener();
      Serial.println(F("Licuadora detenida"));
    }
  }
}

// =========================================================================
//                              SETUP Y LOOP
// =========================================================================
void setup() {
  Serial.begin(9600);
  pinMode(PIN_LED_PWM, OUTPUT);
  pinMode(PIN_LED_ROJO, OUTPUT);
  pinMode(PIN_LED_VERDE, OUTPUT);
  dip.begin();
  s1.begin();
  s2.begin();
  rgb.begin();
  motor.begin();
  Serial.println(F("EXAMEN 1 2026-1 - Parte 2 (Ejercicios 6 al 15)"));
  modoCandidato = dip.leer();
  cambiarModo(modoCandidato);
}

void loop() {
  gestionarSelector();
  switch (modoActual) {
    case 1:  ejercicioTemperatura();       break;
    case 2:  ejercicioPulso();             break;
    case 3:  ejercicioRespiracion();        break;
    case 4:  ejercicioMonitoreoMultiple();  break;
    case 5:  ejercicioAlertaLED();          break;
    case 6:  ejercicioFadePWM();            break;
    case 7:  ejercicioDimmer();             break;
    case 8:  ejercicioHorno();              break;
    case 9:  ejercicioPWMFor();             break;
    case 10: ejercicioTablaColores();       break;
    case 11: ejercicioRGBSerial();          break;
    case 12: ejercicioRGBPulsadores();      break;
    case 13: ejercicioMotorSerial();        break;
    case 14: ejercicioVentilador();         break;
    case 15: ejercicioLicuadora();          break;
    default: break;  // modo 0: solo el menu
  }
}
