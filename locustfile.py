from locust import HttpUser, task, between

class UsuarioAPI(HttpUser):
    # Los usuarios esperan entre 1 y 3 segundos entre cada acción
    wait_time = between(1, 3)
    host = "http://127.0.0.1:8000"

    @task(3)
    def listar(self):
        """Tarea de alta prioridad: Ver productos (GET)"""
        self.client.get("/api/productos/")

    @task(1)
    def crear(self):
        """Tarea de baja prioridad: Crear un producto (POST)"""
        self.client.post(
            "/api/productos/",
            json={
                "nombre": "Monitor Gamer",
                "descripcion": "Pantalla 24 pulgadas Full HD",
                "marca": "Samsung",
                "cantidad_min": 2,
                "cantidad_max": 10,
                "precio": "700000.00"  # Asegúrate de enviar los campos que DRF te pide
            }
        )

    @task(1)
    def actualizar(self):
        """Modificar el producto con ID 1 (PUT)"""
        self.client.put(
            "/api/productos/1/",
            json={
                "nombre": "Mouse Optico Modificado",
                "descripcion": "Mouse ergonómico",
                "marca": "Logitech",
                "cantidad_min": 5,
                "cantidad_max": 30,
                "precio": "50000.00"
            }
        )