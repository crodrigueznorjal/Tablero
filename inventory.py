"""
run_refresh.py — Ejecuta todos los scripts de actualización en secuencia y termina.

Diseñado para Render Cron Job:
  Build Command : pip install -r backend/requirements.txt
  Command       : python backend/scripts/run_refresh.py
  Schedule      : 0 0,8,11,12,15,17 * * *   (12am, 8am, 11am, 12pm, 3pm, 5pm)

Variables de entorno requeridas: MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD,
MYSQL_DATABASE, HANA_HOST, HANA_PORT, HANA_USER, HANA_PASSWORD.
"""

import os
import sys
import subprocess
import logging
from datetime import datetime

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPTS_DIR)
PYTHON      = sys.executable

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.StreamHandler()],
)
log = logging.getLogger(__name__)

SCRIPTS = [
    "ConexionesSO.py",           # Sell OUT desde MySQL (rápido)
    "ConexionesInventarios.py",  # Inventario desde MySQL + HANA
    "MergesInventarios.py",      # Combina parquets de inventario
    "Budget.py",                 # Budget desde MySQL + dims HANA
]

def run(name: str) -> bool:
    path = os.path.join(SCRIPTS_DIR, name)
    log.info(f"▶ {name}...")
    try:
        result = subprocess.run(
            [PYTHON, path],
            capture_output=True,
            text=True,
            cwd=BACKEND_DIR,
            timeout=600,
        )
        if result.returncode == 0:
            log.info(f"✅ {name} OK")
            if result.stdout.strip():
                log.info(result.stdout.strip()[-1000:])
            return True
        else:
            log.error(f"❌ {name} falló (código {result.returncode})")
            if result.stderr:
                log.error(result.stderr[-2000:])
            return False
    except subprocess.TimeoutExpired:
        log.error(f"⏰ {name} excedió 10 minutos — abortado")
        return False
    except Exception as e:
        log.error(f"💥 Error ejecutando {name}: {e}")
        return False


if __name__ == "__main__":
    start = datetime.now()
    log.info(f"=== run_refresh.py iniciado a las {start.strftime('%Y-%m-%d %H:%M:%S')} ===")

    results = {name: run(name) for name in SCRIPTS}

    ok    = sum(v for v in results.values())
    total = len(results)
    elapsed = (datetime.now() - start).total_seconds()

    log.info(f"=== Finalizado: {ok}/{total} scripts OK en {elapsed:.0f}s ===")
    if ok < total:
        failed = [n for n, v in results.items() if not v]
        log.error(f"Scripts con error: {', '.join(failed)}")
        sys.exit(1)
