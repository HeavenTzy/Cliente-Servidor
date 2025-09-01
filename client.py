import socket
import subprocess

def obtener_estado_firewall():
    result = subprocess.run(['netsh', 'advfirewall', 'show', 'allprofiles'], capture_output=True, text=True)
    if "Estado de Firewall = Activado" in result.stdout:
        return "Firewall activado"
    else:
        return "Firewall desactivado"

# Recopilar información
HOST = "127.0.0.1"  # Servidor
PORT = 65124        # Puerto de envío
nombre_maquina = socket.gethostname()  # Obtener el nombre de la máquina
estado_firewall = obtener_estado_firewall()  # Obtener el estado del firewall
tipo_conexion = "IPv4"  # Definir el tipo de conexión (IPv4 por defecto)

# Solicitar dos números al usuario
numero1 = input("Introduce el primer número: ")
numero2 = input("Introduce el segundo número: ")

# Crear la operación de suma
operacion = f"{numero1} + {numero2}"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    ip_local, puerto_local = s.getsockname()

    # Crear el mensaje que será enviado
    mensaje = (
        f"IP: {ip_local}, Puerto: {puerto_local}, "
        f"Firewall: {estado_firewall}, Nombre de la máquina: {nombre_maquina}, "
        f"Tipo de conexión: {tipo_conexion}, Operación: {operacion}"
    )

    # Enviar el mensaje al servidor
    s.sendall(mensaje.encode())

    # Recibir la respuesta del servidor (el resultado de la operación)
    data = s.recv(1024)
    print(f"Resultado de la operación: {data.decode()}")
