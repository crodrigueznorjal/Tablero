"""
refresh_now.py — Fuerza la descarga inmediata de todos los parquets del dashboard.

Orden de ejecución:
  1. ConexionesSI.py         → sell_in_cache.parquet + dim_products + dim_customers (SAP HANA)
  2. ConexionesSO.py         → sell_outLightV2.parquet (MySQL)
  3. ConexionesInventarios.py → Inventario, VentasUnidadesPorArticulo, PrecioCajas (MySQL/HANA)
  4. MergesInventarios.py    → PrecioVsInventario, InventarioPorArticulo (merges derivados)

Uso:
    python scripts/refresh_now.py
"""

import os
import sys
import subprocess
import time
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
load_dotenv(Path(__file__).parent.parent / ".env")

try:
    import requests as _requests
except ImportError:
    _requests = None

API_URL = os.environ.get("DASHBOARD_API_URL", "http://localhost:8000")

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPTS_DIR)
DATA_DIR    = os.path.join(BACKEND_DIR, "data")
PYTHON      = sys.executable

# Parquets con cache guard (5h) en sus scripts — los borramos para forzar descarga
CACHE_GUARDED = [
    "sell_in_cache.parquet",
    "sell_outLightV2.parquet",
]

STEPS = [
    ("ConexionesSI.py",          "Sell IN  (SAP HANA) → sell_in_cache + dim_products + dim_customers"),
    ("ConexionesSO.py",          "Sell OUT (MySQL)    → sell_outLightV2"),
    ("ConexionesInventarios.py", "Inventario (MySQL/HANA) → Inventario, VentasUnidades, PrecioCajas"),
    ("MergesInventarios.py",     "Merges derivados    → PrecioVsInventario, InventarioPorArticulo"),
]


def ts():
    return datetime.now().strftime("%H:%M:%S")


def clear_cache():
    removed = []
    for name in CACHE_GUARDED:
        path = os.path.join(DATA_DIR, name)
        if os.path.exists(path):
            os.remove(path)
            removed.append(name)
    if removed:
        for name in removed:
            print(f"[{ts()}] Cache eliminado: {name}")
    else:
        print(f"[{ts()}] No habia cache previo.")


def run_step(script_name, description):
    path = os.path.join(SCRIPTS_DIR, script_name)
    print(f"\n[{ts()}] >> {description}")
    t0 = time.time()
    result = subprocess.run(
        [PYTHON, "-X", "utf8", path],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=BACKEND_DIR,
    )
    elapsed = time.time() - t0
    if result.returncode == 0:
        print(f"[{ts()}] OK  {script_name} — {elapsed:.0f}s")
        if result.stdout.strip():
            for line in result.stdout.strip().splitlines()[-5:]:
                print(f"      {line}")
    else:
        print(f"[{ts()}] FALLO {script_name} (codigo {result.returncode}) — {elapsed:.0f}s")
        if result.stderr:
            print(result.stderr[-3000:])
        sys.exit(1)


def notify_api():
    if _requests is None:
        print(f"[{ts()}] AVISO: 'requests' no instalado — saltando notificación a la API.")
        return
    try:
        r = _requests.get(f"{API_URL}/api/refresh", timeout=5)
        print(f"[{ts()}] API notificada ({API_URL}/api/refresh) — {r.status_code}")
    except Exception as e:
        print(f"[{ts()}] API no disponible (server apagado?) — los datos se cargarán en el próximo arranque. ({e})")


if __name__ == "__main__":
    print(f"[{ts()}] Refresh completo — {len(STEPS)} pasos\n")
    clear_cache()

    total_t0 = time.time()
    for script, desc in STEPS:
        run_step(script, desc)

    total = time.time() - total_t0
    print(f"\n[{ts()}] Todos los parquets actualizados — {total:.0f}s totales")
    notify_api()
