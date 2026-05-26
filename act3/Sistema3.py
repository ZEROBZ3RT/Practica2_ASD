
from act3.servicio3 import ServicioEbooks, ServicioRestEbooks, MicroservicioNotificaciones
# =====================================================================
# APLICACIÓN CLIENTE (FRONTEND SIMULADO)
# =====================================================================

if __name__ == "__main__":
    print("--- DEMOSTRACIÓN 1: INTERFAZ ESPECÍFICA (Aproximación a Objeto Remoto) ---")
    srv_especifico = ServicioEbooks()
    
    # El cliente conoce exactamente el nombre de los métodos del objeto remoto
    libro = srv_especifico.obtener_detalles_libro("1")
    print(f"[Cliente] Datos del libro expuesto: {libro}")
    
    pedido = srv_especifico.registrar_orden_compra(libro_id="1", cantidad=2)
    print(f"[Cliente] Resultado del pedido específico: {pedido}\n")

    if "error" not in pedido:
        srv_notificaciones = MicroservicioNotificaciones()
        correo_confirmacion = srv_notificaciones.enviar_correo_confirmacion(
            "cliente@ejemplo.com",
            pedido,
        )
        print(f"[Cliente] Notificación enviada: {correo_confirmacion}\n")


    print("--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME (Estilo REST) ---")
    srv_rest = ServicioRestEbooks()
    
    # El cliente interactúa mapeando todo a Recursos (URLs) y Verbos (GET/POST/PUT/DELETE)
    libro_rest = srv_rest.peticion_http("GET", "/libros/1")
    print(f"[Cliente REST] Recurso obtenido: {libro_rest}")
    
    nuevo_pedido = srv_rest.peticion_http("POST", "/pedidos", {"libro_id": "1", "cantidad": 2})
    print(f"[Cliente REST] Resultado POST: {nuevo_pedido}")

    url_pedido = nuevo_pedido.get("url_recurso")
    if url_pedido:
        pedido_actualizado = srv_rest.peticion_http("PUT", url_pedido, {"estado": "pagado"})
        print(f"[Cliente REST] Resultado PUT: {pedido_actualizado}")

    eliminacion_libro = srv_rest.peticion_http("DELETE", "/libros/2")
    print(f"[Cliente REST] Resultado DELETE: {eliminacion_libro}")

    verificacion_libro = srv_rest.peticion_http("GET", "/libros/2")
    print(f"[Cliente REST] Verificación GET tras DELETE: {verificacion_libro}")
