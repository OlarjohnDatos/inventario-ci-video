"""Pruebas de la API HTTP: levantan el servidor real en un hilo y le hacen peticiones."""
import json
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

import pytest

from inventario.api import Manejador


@pytest.fixture
def url_base():
    servidor = HTTPServer(("127.0.0.1", 0), Manejador)  # puerto 0: el sistema elige uno libre
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    yield f"http://127.0.0.1:{servidor.server_port}"
    servidor.shutdown()
    servidor.server_close()


def pedir(url):
    """Devuelve (código HTTP, cuerpo JSON) aunque la respuesta sea un error 4xx."""
    try:
        with urllib.request.urlopen(url) as respuesta:
            return respuesta.status, json.loads(respuesta.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def test_salud(url_base):
    codigo, cuerpo = pedir(url_base + "/salud")
    assert codigo == 200
    assert cuerpo["estado"] == "ok"


def test_inventario(url_base):
    codigo, cuerpo = pedir(url_base + "/inventario")
    assert codigo == 200
    assert "sensor-dht22" in cuerpo["productos"]


def test_ruta_inexistente(url_base):
    codigo, cuerpo = pedir(url_base + "/no-existe")
    assert codigo == 404
