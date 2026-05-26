import uuid

class ServicioEbooks:
    """Simula un microservicio con una Interfaz Específica (Estilo Objeto Remoto)"""
    def __init__(self):
        # Base de datos simulada en el servidor (Objeto con estado)
        self._inventario = {
            "1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
            "2": {"titulo": "El mito del mes hombre", "precio": 30.0}
        }
        self._pedidos = {}

    # --- INTERFAZ ESPECÍFICA ---
    def obtener_detalles_libro(self, libro_id):
        return self._inventario.get(libro_id, None)

    def registrar_orden_compra(self, libro_id, cantidad):
        if libro_id in self._inventario:
            id_pedido = str(uuid.uuid4())[:8]
            total = self._inventario[libro_id]["precio"] * cantidad
            self._pedidos[id_pedido] = {"libro_id": libro_id, "cantidad": cantidad, "total": total}
            return {"id_pedido": id_pedido, "total": total, "estado": "creado"}
        return {"error": "Libro no encontrado"}


class ServicioRestEbooks:
    """Simula un microservicio accesible mediante una Interfaz Uniforme (Estilo REST)"""
    def __init__(self):
        self._recursos = {
            "/libros/1": {"titulo": "Sistemas Distribuidos 101", "precio": 25.0},
            "/libros/2": {"titulo": "El mito del mes hombre", "precio": 30.0},
            "/pedidos": {}
        }

    # --- INTERFAZ UNIFORME (Solo 4 operaciones fijas) ---
    def peticion_http(self, metodo, url, parametros=None):
        metodo = metodo.upper()
        
        if metodo == "GET":
            # Obtener el estado de un recurso
            return self._recursos.get(url, {"error": "404 Not Found"})
            
        elif metodo == "POST":
            # Crear un nuevo recurso
            if url == "/pedidos":
                id_pedido = str(uuid.uuid4())[:8]
                nueva_url = f"/pedidos/{id_pedido}"
                self._recursos[nueva_url] = {
                    "libro_id": parametros.get("libro_id"),
                    "cantidad": parametros.get("cantidad"),
                    "estado": "creado"
                }
                return {"status": "21 Created", "url_recurso": nueva_url}
                
        elif metodo == "PUT":
            # Modificar un recurso existente (Transferir nuevo estado)
            if url in self._recursos:
                self._recursos[url].update(parametros)
                return {"status": "200 OK", "recurso": self._recursos[url]}
                
        elif metodo == "DELETE":
            # Eliminar un recurso
            if url in self._recursos:
                del self._recursos[url]
                return {"status": "200 OK", "mensaje": "Recurso eliminado"}
                
        return {"error": "405 Method Not Allowed o Recurso Inválido"}


class MicroservicioNotificaciones:
    """Simula un microservicio desacoplado para enviar confirmaciones por correo."""

    def enviar_correo_confirmacion(self, email, datos_pedido):
        return {
            "destinatario": email,
            "mensaje": "Correo de confirmación enviado",
            "datos_pedido": datos_pedido,
        }
