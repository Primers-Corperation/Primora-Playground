"""Vercel entry point: the Primora playground API (primora_backend.py) served under /api.

The Flask routes are defined at the root ("/run", "/joke", ...). The playground calls them as
"/api/run", "/api/joke", so this strips the /api prefix before handing the request to Flask.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from primora_backend import app as backend  # noqa: E402


def app(environ, start_response):
    path = environ.get("PATH_INFO", "")
    if path == "/api" or path.startswith("/api/"):
        environ["PATH_INFO"] = path[4:] or "/"
        environ["SCRIPT_NAME"] = environ.get("SCRIPT_NAME", "") + "/api"
    return backend(environ, start_response)
