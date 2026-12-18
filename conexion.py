
import os
from pathlib import Path
from dotenv import load_dotenv
from supabase import create_client

# Cargar credenciales desde .env
load_dotenv(Path(__file__).with_name(".env"))

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Conectar con Supabase
if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError("Faltan las credenciales en el archivo .env")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


def obtener_medicamentos():
    return supabase.table("medicamentos").select("*").execute().data


def obtener_clientes():
    return supabase.table("clientes").select("*").execute().data


def obtener_ventas():
    return supabase.table("ventas").select("*").execute().data


def obtener_detalle_ventas():
    return supabase.table("detalle_ventas").select("*").execute().data


def obtener_comprobantes():
    return supabase.table("comprobantes").select("*").execute().data
