"""Pruebas de la llamada a Gemini sin red: se simula requests.post."""
import json

import pytest
import requests

from core import llm

RESPUESTA = {"red_base": "192.168.10.0/24", "sedes": [{"nombre": "Principal", "usuarios": 10}],
             "lans": [{"sede": "Principal", "nombre": "LAN-Principal", "hosts": 10}], "enlaces": []}


class Resp:
    def __init__(self, codigo, cuerpo):
        self.status_code, self._cuerpo = codigo, cuerpo
        self.text = json.dumps(cuerpo)

    def json(self):
        return self._cuerpo


def ok():
    return Resp(200, {"candidates": [{"content": {"parts": [{"text": json.dumps(RESPUESTA)}]}}]})


def test_gemini_pide_poco_razonamiento(monkeypatch):
    enviados = []
    monkeypatch.setattr(llm.requests, "post", lambda url, **kw: enviados.append(kw) or ok())
    llm.extraer_con_llm("x", "gemini", "gemini-3.5-flash", api_key="k")
    assert enviados[0]["json"]["generationConfig"]["thinkingConfig"] == {"thinkingLevel": "low"}
    assert enviados[0]["timeout"] == llm.TIMEOUT_POR_DEFECTO


def test_gemini_reintenta_sin_thinking_si_no_lo_acepta(monkeypatch):
    enviados = []

    def post(url, **kw):
        enviados.append(json.loads(json.dumps(kw["json"])))
        if "thinkingConfig" in kw["json"]["generationConfig"]:
            return Resp(400, {"error": {"message": "Unknown name \"thinkingConfig\""}})
        return ok()

    monkeypatch.setattr(llm.requests, "post", post)
    assert llm.extraer_con_llm("x", "gemini", "gemini-3.5-flash", api_key="k")["red_base"] == "192.168.10.0/24"
    assert len(enviados) == 2 and "thinkingConfig" not in enviados[1]["generationConfig"]


def test_timeout_no_se_reintenta(monkeypatch):
    llamadas = []

    def post(url, **kw):
        llamadas.append(1)
        raise requests.Timeout()

    monkeypatch.setattr(llm.requests, "post", post)
    with pytest.raises(llm.ErrorLLM, match="no respondió"):
        llm.extraer_con_llm("x", "gemini", "gemini-3.5-flash", api_key="k")
    assert len(llamadas) == 1
