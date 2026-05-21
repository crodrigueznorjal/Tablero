"""
scheduler.py — Automatiza la descarga y actualización de parquets.

Ejecutar una sola vez y dejar corriendo:
    python scripts/scheduler.py

Horarios configurables abajo en SCHEDULE_CONFIG.
Los scripts se corren como subprocesos para que un error en uno
no mate el scheduler completo.
"""

import os
import sys
import subprocess
import logging
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
load_dotenv(Path(__file__).parent.parent / ".env")

import schedule
import time

# ── Rutas ───────────────────────────────────────────────────
SCRIPTS_DIR  = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR  = os.path.dirname(SCRIPTS_DIR)
PYTHON       = sys.executable          # mismo intérprete que corre el scheduler

# ── Logging ─────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(os.path.join(BACKEND_DIR, "scheduler.log"), encoding="utf-8"),
    ],
)
log = logging.getLogger(__name__)

# ── Runner genérico ─────────────────────────────────────────
def run_script(name: str) -> None:
    path = os.path.join(SCRIPTS_DIR, name)
    log.info(f"▶ Iniciando {name}...")
    try:
        result = subprocess.run(
            [PYTHON, path],
            capture_output=True,
            text=True,
            cwd=BACKEND_DIR,       # cwd = backend/ para que las rutas relativas funcionen
            timeout=600,           # máximo 10 minutos por script
        )
        if result.returncode == 0:
            log.info(f"✅ {name} completado")
        else:
            log.error(f"❌ {name} terminó con error (código {result.returncode})")
            if result.stderr:
                log.error(result.stderr[-2000:])   # últimas 2000 chars del error
    except subprocess.TimeoutExpired:
        log.error(f"⏰ {name} excedió el timeout de 10 minutos")
    except Exception as e:
        log.error(f"💥 Error ejecutando {name}: {e}")

# ── Jobs ────────────────────────────────────────────────────
def job_sell_in():
    """Descarga Sell IN desde SAP HANA y guarda sell_in_cache.parquet + dims."""
    run_script("ConexionesSI.py")

def job_sell_out():
    """Descarga Sell OUT desde MySQL y guarda sell_outLightV2.parquet."""
    run_script("ConexionesSO.py")

def job_inventarios():
    """Descarga inventario desde MySQL/HANA y ejecuta los merges."""
    run_script("ConexionesInventarios.py")
    run_script("MergesInventarios.py")

# ── SCHEDULE CONFIG ─────────────────────────────────────────
# Ajustá los horarios a lo que necesites.
# Formato: "HH:MM" en hora local.
#
# Orden recomendado:
#   01:30 → SI (HANA, tarda más; genera dims que SO e inventarios necesitan)
#   02:00 → SO (MySQL, más rápido)
#   02:30 → Inventarios (lee dims ya generados por SI)
#   13:30 → SI segunda corrida
#   14:00 → SO segunda corrida

schedule.every().day.at("01:30").do(job_sell_in)       # Sell IN: genera dims + cache
schedule.every().day.at("02:00").do(job_sell_out)      # Sell OUT: desde MySQL
schedule.every().day.at("02:30").do(job_inventarios)   # Inventario: MySQL/HANA + merges
schedule.every().day.at("13:30").do(job_sell_in)       # Segunda corrida SI
schedule.every().day.at("14:00").do(job_sell_out)      # Segunda corrida SO

# ── Loop principal ───────────────────────────────────────────
if __name__ == "__main__":
    log.info("🚀 Scheduler iniciado")
    log.info("   Sell IN      → todos los días 01:30 y 13:30")
    log.info("   Sell OUT     → todos los días 02:00 y 14:00")
    log.info("   Inventarios  → todos los días 02:30")
    log.info("   Presioná Ctrl+C para detener\n")

    # Correr una vez al arrancar para tener datos frescos de entrada
    log.info("⚡ Corrida inicial al arranque...")
    job_sell_in()
    job_sell_out()
    job_inventarios()

    while True:
        schedule.run_pending()
        time.sleep(60)
