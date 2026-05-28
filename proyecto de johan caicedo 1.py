"""
Sistema de Gestión de Citas Médicas
Algoritmo I - Segundo Corte
Implementación en Python - Programación Orientada a Objetos
"""

import json
import os
from abc import ABC, abstractmethod
from datetime import date, datetime
from typing import Optional



# CLASE ABSTRACTA PERSONA 

class Persona(ABC):
    

    def __init__(self, cedula: str, nombre: str, telefono: str,
                 email: str, fecha_nacimiento: date):
        self.__cedula = cedula
        self.__nombre = nombre
        self.__telefono = telefono
        self.__email = email
        self.__fecha_nacimiento = fecha_nacimiento

    #  Getters para leer un valor sque no se puede modificar 
    def get_cedula(self) -> str:
        return self.__cedula

    def get_nombre(self) -> str:
        return self.__nombre

    def get_telefono(self) -> str:
        return self.__telefono

    def get_email(self) -> str:
        return self.__email

    def get_fecha_nacimiento(self) -> date:
        return self.__fecha_nacimiento

    # --- Setters esto es para poder modificar el valor privado 
    def set_telefono(self, telefono: str):
        self.__telefono = telefono

    def set_email(self, email: str):
        self.__email = email

    # --- Métodos ---
    def calcular_edad(self) -> int:
        """Calcula la edad de la persona en años."""
        hoy = date.today()
        edad = hoy.year - self.__fecha_nacimiento.year
        if (hoy.month, hoy.day) < (self.__fecha_nacimiento.month,
                                   self.__fecha_nacimiento.day):
            edad -= 1
        return edad

    def actualizar_contacto(self, telefono: str, email: str):
        """Actualiza el teléfono y correo de la persona."""
        self.__telefono = telefono
        self.__email = email
        print(f"Contacto actualizado para {self.__nombre}.")

    @abstractmethod
    def obtener_informacion(self) -> str:
        """Método abstracto: cada subclase retorna su información específica."""
        pass

    def __str__(self) -> str:
        return self.obtener_informacion()


# CLASE ESPECIALIDAD


class Especialidad:
    """Representa una especialidad médica disponible en la institución."""

    def __init__(self, codigo: str, nombre: str,
                 descripcion: str, duracion_cita: int = 30):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__duracion_cita = duracion_cita  # en minutos

    def get_codigo(self) -> str:
        return self.__codigo

    def get_nombre(self) -> str:
        return self.__nombre

    def get_duracion_cita(self) -> int:
        return self.__duracion_cita

    def obtener_info(self) -> str:
        return (f"Especialidad: {self.__nombre} | "
                f"Duración consulta: {self.__duracion_cita} min | "
                f"Descripción: {self.__descripcion}")

    def __str__(self) -> str:
        return self.__nombre


# CLASE CONSULTORIO

class Consultorio:
    """Representa el espacio físico donde se realizan las consultas."""

    def __init__(self, numero: str, piso: int, especialidad_asignada: str):
        self.__numero = numero
        self.__piso = piso
        self.__especialidad_asignada = especialidad_asignada
        self.__disponible = True

    def get_numero(self) -> str:
        return self.__numero

    def get_piso(self) -> int:
        return self.__piso

    def is_disponible(self) -> bool:
        return self.__disponible

    def habilitar(self):
        self.__disponible = True
        print(f"Consultorio {self.__numero} habilitado.")

    def deshabilitar(self):
        self.__disponible = False
        print(f"Consultorio {self.__numero} deshabilitado.")

    def __str__(self) -> str:
        estado = "Disponible" if self.__disponible else "No disponible"
        return (f"Consultorio {self.__numero} | Piso {self.__piso} | "
                f"Especialidad: {self.__especialidad_asignada} | {estado}")


# CLASE CITA


class Cita:
   
    
    ESTADOS = ["programada", "confirmada", "atendida", "cancelada"]

    def __init__(self, codigo: str, paciente, medico,
                 consultorio: Consultorio, fecha_hora: datetime, motivo: str):
        self.__codigo = codigo
        self.__paciente = paciente
        self.__medico = medico
        self.__consultorio = consultorio
        self.__fecha_hora = fecha_hora
        self.__motivo = motivo
        self.__estado = "programada"
        self.__observaciones = ""

    def get_codigo(self) -> str:
        return self.__codigo

    def get_estado(self) -> str:
        return self.__estado

    def get_fecha_hora(self) -> datetime:
        return self.__fecha_hora

    def get_medico(self):
        return self.__medico

    def get_paciente(self):
        return self.__paciente

    def confirmar(self):
        if self.__estado == "programada":
            self.__estado = "confirmada"
            print(f"Cita {self.__codigo} confirmada para el "
                  f"{self.__fecha_hora.strftime('%d/%m/%Y %H:%M')}.")
        else:
            print(f"No se puede confirmar: estado actual es '{self.__estado}'.")

    def cancelar(self, motivo: str = ""):
        if self.__estado in ["programada", "confirmada"]:
            self.__estado = "cancelada"
            print(f"Cita {self.__codigo} cancelada. {motivo}")
        else:
            print(f"No se puede cancelar: estado actual es '{self.__estado}'.")

    def atender(self, observaciones: str):
        if self.__estado in ["programada", "confirmada"]:
            self.__estado = "atendida"
            self.__observaciones = observaciones
            print(f"Cita {self.__codigo} atendida. Observaciones registradas.")
        else:
            print(f"No se puede atender: estado actual es '{self.__estado}'.")

    def obtener_detalles(self) -> str:
        return (
            f"\n{'='*50}\n"
            f"  DETALLE DE CITA\n"
            f"{'='*50}\n"
            f"  Código       : {self.__codigo}\n"
            f"  Paciente     : {self.__paciente.get_nombre()}\n"
            f"  Médico       : Dr(a). {self.__medico.get_nombre()}\n"
            f"  Consultorio  : {self.__consultorio}\n"
            f"  Fecha/Hora   : {self.__fecha_hora.strftime('%d/%m/%Y %H:%M')}\n"
            f"  Motivo       : {self.__motivo}\n"
            f"  Estado       : {self.__estado.upper()}\n"
            f"  Observaciones: {self.__observaciones or 'Ninguna'}\n"
            f"{'='*50}"
        )

    def __str__(self) -> str:
        return (f"Cita [{self.__codigo}] | "
                f"{self.__fecha_hora.strftime('%d/%m/%Y %H:%M')} | "
                f"Paciente: {self.__paciente.get_nombre()} | "
                f"Estado: {self.__estado}")


# CLASE PACIENTE


class Paciente(Persona):
    

    def __init__(self, cedula: str, nombre: str, telefono: str,
                 email: str, fecha_nacimiento: date,
                 codigo_paciente: str, tipo_sangre: str = "No registrado"):
        super().__init__(cedula, nombre, telefono, email, fecha_nacimiento)
        self.__codigo_paciente = codigo_paciente
        self.__tipo_sangre = tipo_sangre
        self.__historial_medico = ""
        self.__alergias: list[str] = []
        self.__citas: list[Cita] = []

    def get_codigo(self) -> str:
        return self.__codigo_paciente

    def get_tipo_sangre(self) -> str:
        return self.__tipo_sangre

    def get_citas(self) -> list:
        return self.__citas

    def get_alergias(self) -> list:
        return self.__alergias

    def agregar_alergia(self, alergia: str):
        if alergia not in self.__alergias:
            self.__alergias.append(alergia)

    def actualizar_historial(self, nota: str):
        self.__historial_medico += f"\n[{date.today()}] {nota}"

    def agregar_cita(self, cita: Cita):
        """Agrega una cita al registro del paciente (composición)."""
        self.__citas.append(cita)

    def cancelar_cita(self, codigo_cita: str):
        for cita in self.__citas:
            if cita.get_codigo() == codigo_cita:
                cita.cancelar(f"Cancelada por el paciente {self.get_nombre()}.")
                return
        print(f"No se encontró la cita con código {codigo_cita}.")

    def ver_historial(self):
        print(f"\nHistorial de citas de {self.get_nombre()}:")
        if not self.__citas:
            print("  Sin citas registradas.")
        else:
            for cita in self.__citas:
                print(f"  {cita}")

    # --- MÉTODOS PARA PERSISTENCIA JSON ---
    def to_dict(self) -> dict:
        """Serializa los datos del objeto Paciente a un diccionario estructurado."""
        return {
            "cedula": self.get_cedula(),
            "nombre": self.get_nombre(),
            "telefono": self.get_telefono(),
            "email": self.get_email(),
            "fecha_nacimiento": self.get_fecha_nacimiento().isoformat(),  # Convierte date a string 'YYYY-MM-DD'
            "codigo_paciente": self.__codigo_paciente,
            "tipo_sangre": self.__tipo_sangre,
            "alergias": self.__alergias
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Reconstruye un objeto Paciente a partir de un diccionario."""
        fecha_nac = date.fromisoformat(data["fecha_nacimiento"])
        paciente = cls(
            cedula=data["cedula"],
            nombre=data["nombre"],
            telefono=data["telefono"],
            email=data["email"],
            fecha_nacimiento=fecha_nac,
            codigo_paciente=data["codigo_paciente"],
            tipo_sangre=data["tipo_sangre"]
        )
        for alergia in data.get("alergias", []):
            paciente.agregar_alergia(alergia)
        return paciente

    def obtener_informacion(self) -> str:
        alergias = ", ".join(self.__alergias) if self.__alergias else "Ninguna"
        return (
            f"[PACIENTE] {self.get_nombre()} | Cédula: {self.get_cedula()} | "
            f"Código: {self.__codigo_paciente} | "
            f"Sangre: {self.__tipo_sangre} | "
            f"Edad: {self.calcular_edad()} años | "
            f"Alergias: {alergias}"
        )


# CLASE MÉDICO


class Medico(Persona):
   

    def __init__(self, cedula: str, nombre: str, telefono: str,
                 email: str, fecha_nacimiento: date,
                 codigo_medico: str, registro_medico: str,
                 especialidad: Especialidad):
        super().__init__(cedula, nombre, telefono, email, fecha_nacimiento)
        self.__codigo_medico = codigo_medico
        self.__registro_medico = registro_medico
        self.__especialidad = especialidad      # Asociación
        self.__disponibilidad: dict = {}        # {"Lunes": ["08:00","09:00",...]}
        self.__agenda: list[Cita] = []          # Composición

    def get_codigo(self) -> str:
        return self.__codigo_medico

    def get_especialidad(self) -> Especialidad:
        return self.__especialidad

    def get_agenda(self) -> list:
        return self.__agenda

    def marcar_disponibilidad(self, dia: str, horarios: list[str]):
        """Registra los horarios disponibles para un día específico."""
        self.__disponibilidad[dia] = horarios

    def esta_disponible(self, fecha_hora: datetime) -> bool:
        """Verifica si el médico tiene disponibilidad en una fecha/hora."""
        dia = fecha_hora.strftime("%A")
        hora = fecha_hora.strftime("%H:%M")
        dias_es = {
            "Monday": "Lunes", "Tuesday": "Martes", "Wednesday": "Miércoles",
            "Thursday": "Jueves", "Friday": "Viernes",
            "Saturday": "Sábado", "Sunday": "Domingo"
        }
        dia_es = dias_es.get(dia, dia)
        if dia_es not in self.__disponibilidad:
            return False
        if hora not in self.__disponibilidad[dia_es]:
            return False
        for cita in self.__agenda:
            if (cita.get_fecha_hora() == fecha_hora and
                    cita.get_estado() not in ["cancelada"]):
                return False
        return True

    def agregar_cita_agenda(self, cita: Cita):
        """Agrega una cita a la agenda del médico."""
        self.__agenda.append(cita)

    def atender_cita(self, codigo_cita: str, observaciones: str):
        """El médico atiende una cita y registra observaciones."""
        for cita in self.__agenda:
            if cita.get_codigo() == codigo_cita:
                cita.atender(observaciones)
                return
        print(f"No se encontró la cita {codigo_cita} en la agenda.")

    def consultar_agenda(self):
        print(f"\nAgenda de Dr(a). {self.get_nombre()} "
              f"— {self.__especialidad.get_nombre()}:")
        citas_activas = [c for c in self.__agenda
                         if c.get_estado() != "cancelada"]
        if not citas_activas:
            print("  Sin citas programadas.")
        else:
            for cita in citas_activas:
                print(f"  {cita}")

    def obtener_informacion(self) -> str:
        return (
            f"[MÉDICO] Dr(a). {self.get_nombre()} | "
            f"Cédula: {self.get_cedula()} | "
            f"Reg. Médico: {self.__registro_medico} | "
            f"Especialidad: {self.__especialidad.get_nombre()} | "
            f"Citas en agenda: {len(self.__agenda)}"
        )




class Administrativo(Persona):
    """
    Hereda de Persona. Gestiona las operaciones de agendamiento.
    Polimorfismo: sobreescribe obtener_informacion().
    """

    def __init__(self, cedula: str, nombre: str, telefono: str,
                 email: str, fecha_nacimiento: date,
                 codigo_empleado: str, cargo: str):
        super().__init__(cedula, nombre, telefono, email, fecha_nacimiento)
        self.__codigo_empleado = codigo_empleado
        self.__cargo = cargo
        self.__citas_gestionadas = 0

    def get_codigo_empleado(self) -> str:
        return self.__codigo_empleado

    def agendar_cita_para(self, sistema, paciente: Paciente,
                          medico: Medico, consultorio: Consultorio,
                          fecha_hora: datetime, motivo: str) -> Optional[Cita]:
        """Agenda una cita usando el sistema central."""
        cita = sistema.crear_cita(paciente, medico, consultorio,
                                  fecha_hora, motivo)
        if cita:
            self.__citas_gestionadas += 1
        return cita

    def cancelar_cita(self, cita: Cita, motivo: str = ""):
        """Cancela una cita del sistema."""
        cita.cancelar(f"Cancelada por {self.get_nombre()} (Admin). {motivo}")

    def buscar_medico_disponible(self, medicos: list[Medico],
                                 especialidad: str,
                                 fecha_hora: datetime) -> list[Medico]:
        """Encuentra médicos disponibles en una especialidad y horario."""
        disponibles = [
            m for m in medicos
            if m.get_especialidad().get_nombre() == especialidad
            and m.esta_disponible(fecha_hora)
        ]
        return disponibles

    def generar_reporte(self, sistema) -> str:
        """Genera un resumen estadístico del sistema."""
        return sistema.generar_estadisticas()

    def obtener_informacion(self) -> str:
        return (
            f"[ADMINISTRATIVO] {self.get_nombre()} | "
            f"Cédula: {self.get_cedula()} | "
            f"Empleado: {self.__codigo_empleado} | "
            f"Cargo: {self.__cargo} | "
            f"Citas gestionadas: {self.__citas_gestionadas}"
        )



# CLASE SISTEMA DE GESTIÓN


class SistemaGestion:
 

    def __init__(self, nombre_institucion: str):
        self.__nombre = nombre_institucion
        self.__pacientes: dict[str, Paciente] = {}
        self.__medicos: dict[str, Medico] = {}
        self.__consultorios: dict[str, Consultorio] = {}
        self.__citas: dict[str, Cita] = {}
        self.__contador_citas = 1

    def registrar_paciente(self, paciente: Paciente, mostrar_mensaje: bool = True):
        self.__pacientes[paciente.get_codigo()] = paciente
        if mostrar_mensaje:
            print(f"✓ Paciente registrado exitosamente: {paciente.get_nombre()}")

    def registrar_medico(self, medico: Medico):
        self.__medicos[medico.get_codigo()] = medico

    def registrar_consultorio(self, consultorio: Consultorio):
        self.__consultorios[consultorio.get_numero()] = consultorio

    def crear_cita(self, paciente: Paciente, medico: Medico,
                   consultorio: Consultorio, fecha_hora: datetime,
                   motivo: str) -> Optional[Cita]:
        """Orquesta la creación de una cita verificando disponibilidad."""
        if not medico.esta_disponible(fecha_hora):
            print(f"  ✗ El Dr(a). {medico.get_nombre()} no está disponible "
                  f"en {fecha_hora.strftime('%d/%m/%Y %H:%M')}.")
            return None
        if not consultorio.is_disponible():
            print(f"  ✗ El consultorio {consultorio.get_numero()} "
                  f"no está disponible.")
            return None

        codigo = f"CITA-{self.__contador_citas:04d}"
        self.__contador_citas += 1

        cita = Cita(codigo, paciente, medico, consultorio, fecha_hora, motivo)
        self.__citas[codigo] = cita

        medico.agregar_cita_agenda(cita)
        paciente.agregar_cita(cita)

        print(f"  ✓ Cita creada exitosamente: {codigo}")
        return cita

    def listar_pacientes(self):
        """Muestra de manera clara la lista de pacientes registrados."""
        if not self.__pacientes:
            print("  [El sistema no cuenta con pacientes registrados actualmente]")
        else:
            for idx, paciente in enumerate(self.__pacientes.values(), 1):
                print(f"  {idx}. {paciente.obtener_informacion()}")

    # --- PERSISTENCIA JSON ---
    def guardar_pacientes_json(self, ruta_archivo: str = "pacientes.json"):
        """Convierte el diccionario de objetos Paciente a formato JSON y lo guarda en disco."""
        datos_serializados = {codigo: p.to_dict() for codigo, p in self.__pacientes.items()}
        try:
            with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
                json.dump(datos_serializados, archivo, ensure_ascii=False, indent=4)
            print(f" Base de datos actualizada: guardada en '{ruta_archivo}'.")
        except Exception as e:
            print(f"✗ Error crítico al guardar en JSON: {e}")

    def cargar_pacientes_json(self, ruta_archivo: str = "pacientes.json"):
        """Lee el archivo JSON de disco y reconstruye los objetos Paciente en memoria."""
        if not os.path.exists(ruta_archivo):
            print(f"ℹ Archivo '{ruta_archivo}' no encontrado. Se iniciará con registros vacíos.")
            return
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
                datos_cargados = json.load(archivo)
            for codigo, datos_paciente in datos_cargados.items():
                paciente = Paciente.from_dict(datos_paciente)
                # Registra o sobreescribe en el diccionario de la fachada
                self.registrar_paciente(paciente, mostrar_mensaje=False)
            print(f" Datos cargados con éxito desde '{ruta_archivo}' ({len(datos_cargados)} pacientes).")
        except Exception as e:
            print(f"✗ Error al parsear o leer el archivo JSON: {e}")

    def generar_estadisticas(self) -> str:
        total = len(self.__citas)
        atendidas = sum(1 for c in self.__citas.values()
                        if c.get_estado() == "atendida")
        canceladas = sum(1 for c in self.__citas.values()
                         if c.get_estado() == "cancelada")
        programadas = total - atendidas - canceladas

        return (
            f"\n{'='*50}\n"
            f"  REPORTE — {self.__nombre}\n"
            f"{'='*50}\n"
            f"  Pacientes registrados : {len(self.__pacientes)}\n"
            f"  Médicos registrados   : {len(self.__medicos)}\n"
            f"  Consultorios          : {len(self.__consultorios)}\n"
            f"  Total citas           : {total}\n"
            f"    - Programadas/Conf. : {programadas}\n"
            f"    - Atendidas         : {atendidas}\n"
            f"    - Canceladas        : {canceladas}\n"
            f"{'='*50}"
        )


# MENU INTERACTIVO Y FLUJO PRINCIPAL


def mostrar_menu_consola(sistema_central: SistemaGestion):
  
    while True:
        print("\n" + "═"*50)
        print("     SISTEMA DE GESTIÓN MÉDICA - CONTROL PANEL")
        print("═"*50)
        print("  1. Registrar un nuevo Paciente")
        print("  2. Listar Pacientes en el Sistema")
        print("  3. Guardar cambios en archivo JSON")
        print("  4. Cargar registros desde archivo JSON")
        print("  5. Ver estadísticas generales del sistema")
        print("  6. Salir")
        print("═"*50)
        
        opcion = input("Seleccione una opción (1-6): ").strip()
        
        if opcion == "1":
            print("\n--- FORMULARIO DE REGISTRO DE PACIENTE ---")
            cedula = input("Cédula/DNI: ").strip()
            nombre = input("Nombre completo: ").strip()
            telefono = input("Número de Teléfono: ").strip()
            email = input("Correo electrónico: ").strip()
            
            # Validación robusta de la fecha
            while True:
                fecha_str = input("Fecha de nacimiento (Formato AAAA-MM-DD): ").strip()
                try:
                    fecha_nacimiento = datetime.strptime(fecha_str, "%Y-%m-%d").date()
                    break
                except ValueError:
                    print(" ✗ Formato incorrecto. Por favor use el patrón de ejemplo: 1998-07-24")
            
            codigo_paciente = input("Asigne un Código único (ej. PAC-003): ").strip()
            tipo_sangre = input("Tipo de Sangre (ej. O+, AB-): ").strip() or "No registrado"
            
            # Construcción estructurada orientada a objetos
            nuevo_p = Paciente(
                cedula=cedula, nombre=nombre, telefono=telefono,
                email=email, fecha_nacimiento=fecha_nacimiento,
                codigo_paciente=codigo_paciente, tipo_sangre=tipo_sangre
            )
            
            # Manejo iterativo de listas de datos (alergias)
            alergias_raw = input("¿Sufre de alergias? (Escríbalas separadas por comas, o presione Enter): ").strip()
            if alergias_raw:
                lista_alergias = [a.strip() for a in alergias_raw.split(",") if a.strip()]
                for alergia in lista_alergias:
                    nuevo_p.agregar_alergia(alergia)
            
            sistema_central.registrar_paciente(nuevo_p)
            
        elif opcion == "2":
            print("\n--- HISTORIAL DE PACIENTES REGISTRADOS EN MEMORIA ---")
            sistema_central.listar_pacientes()
            
        elif opcion == "3":
            sistema_central.guardar_pacientes_json()
            
        elif opcion == "4":
            sistema_central.cargar_pacientes_json()
            
        elif opcion == "5":
            print(sistema_central.generar_estadisticas())
            
        elif opcion == "6":
            confirmar_salida = input("¿Desea resguardar los cambios en el JSON antes de salir? (S/N): ").strip().lower()
            if confirmar_salida in ["s", "si", ""]:
                sistema_central.guardar_pacientes_json()
            print("\n¡Cierre de sesión exitoso! Apagando el sistema médico.")
            break
        else:
            print(" ✗ Opción inválida. Digite un número entre 1 y 6.")


if __name__ == "__main__":
    # Inicialización del entorno
    sistema = SistemaGestion("Clínica San Juan de Dios")

    # Intentamos precargar los datos existentes del  archivo JSON
    sistema.cargar_pacientes_json()

    # Pre-cargar la  base de las Especialidades, Médicos, Consultorios
    cardiologia = Especialidad("ESP-001", "Cardiología", "Enfermedades del corazón", 45)
    pediatria = Especialidad("ESP-002", "Pediatría", "Atención médica a niños", 30)

    medico1 = Medico("12345678", "Carlos Rodríguez", "3001234567", "c.rodriguez@clinica.com", date(1975, 3, 15), "MED-001", "RM-9876", cardiologia)
    medico1.marcar_disponibilidad("Lunes", ["08:00", "09:00", "10:00", "11:00"])
    medico2 = Medico("87654321", "Ana Martínez", "3109876543", "a.martinez@clinica.com", date(1982, 7, 20), "MED-002", "RM-5432", pediatria)
    medico2.marcar_disponibilidad("Martes", ["08:00", "09:00", "10:00"])

    sistema.registrar_medico(medico1)
    sistema.registrar_medico(medico2)
    sistema.registrar_consultorio(Consultorio("C-101", 1, "Cardiología"))
    sistema.registrar_consultorio(Consultorio("C-205", 2, "Pediatría"))

    # Arrancar la interfaz de consola interactiva para el usuario
    mostrar_menu_consola(sistema)