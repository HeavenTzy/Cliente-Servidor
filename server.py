import socket

HOST = "127.0.0.1"  # Dirección del propio equipo loopback
PORT = 65124        # Puerto de escucha

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor escuchando en {HOST}:{PORT}")

    conn, addr = s.accept()

    with conn:
        print(f"Conectado a {addr}:")
        while True:
            data = conn.recv(1024)
            if not data:
                break

            # Convertir los datos recibidos a cadena
            mensaje = data.decode()
            print("Datos recibidos:", mensaje)

            # Intentar extraer la operación usando un marcador claro
            try:
                # Busca la parte que contiene la operación
                if "Operación:" in mensaje:
                    partes = mensaje.split("Operación:")
                    operacion = partes[1].strip()  # Quita espacios en blanco

                    # Verificar si la operación es una suma
                    if '+' in operacion:
                        resultado = eval(operacion)  # Evalúa la operación aritmética
                        respuesta = f"Resultado: {resultado}"
                    else:
                        respuesta = "Solo se permiten operaciones de suma."
                else:
                    respuesta = "No se encontró ninguna operación en el mensaje."
            except Exception as e:
                respuesta = f"Error al procesar la operación: {e}"

            # Enviar el resultado de vuelta al cliente
            conn.sendall(respuesta.encode())
