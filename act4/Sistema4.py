
from servicio4 import ServicioEbooks, ServicioRestEbooks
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


    print("--- DEMOSTRACIÓN 2: INTERFAZ UNIFORME (Estilo REST) ---")
    
    srv_rest = ServicioRestEbooks()
    
    libro_rest = srv_rest.peticion_http("GET", "/libros/999")
    print(f"[Cliente REST] Recurso obtenido: {libro_rest}")
    
