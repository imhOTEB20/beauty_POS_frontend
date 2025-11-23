import requests
from models.entities import Response

class APIAuthClient:
    BASE_URL = "http://localhost:8080/api"
    LOGIN_ENDPOINT = "/auth/login"
    HEADERS = {"Content-Type": "application/json"}
    jwt = None

    @classmethod
    def login(cls, username: str, password: str) -> Response:
        """Envía credenciales y guarda el token si es válido."""
        url = cls.BASE_URL + cls.LOGIN_ENDPOINT
        payload = {"username": username, "password": password}

        try:
            response = requests.post(url, json=payload, headers=cls.HEADERS)
            response.raise_for_status()
            return Response(response.status_code, response.json()) if response else Response(status_code=500)
        except requests.exceptions.ConnectionError as e:
            return Response(500, message="Error de conexión: el servidor no está disponible.")
        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 401:
                return Response(e.response.status_code, message="Credenciales incorrectas. Usuario o Contraseña invalidos.")
            else:
                return Response(500, message=str(e))
        except requests.exceptions.RequestException as e:
            return Response(500, message=str(e))

    @classmethod
    def get_headers(cls) -> dict:
        """Devuelve los headers con el token JWT si está disponible."""
        if not cls.jwt.token:
            raise ValueError("No estás autenticado. Usá login primero.")
        return {
            "Authorization": f"Bearer {cls.jwt.token}",
            "Content-Type": "application/json"
        }

    @classmethod
    def get(cls, endpoint: str, params: dict = None) -> dict:
        """Realiza una consulta GET autenticada."""
        url = cls.BASE_URL + endpoint
        response = requests.get(url, headers=cls.get_headers(), params=params)
        response.raise_for_status()
        return response.json()

    @classmethod
    def post(cls, endpoint: str, data: dict) -> dict:
        """Envía datos con POST autenticado."""
        url = cls.BASE_URL + endpoint
        response = requests.post(url, headers=cls.get_headers(), json=data)
        response.raise_for_status()
        return response.json()