
import os
from pathlib import Path

from dotenv import load_dotenv
from supabase import create_client, Client

caminho_env = Path(__file__).with_name(".env")
load_dotenv(caminho_env, override=True)

url = os.getenv("SUPABASE_URL")
chave = os.getenv("SUPABASE_KEY")

if not url or not chave:
    raise RuntimeError(
        "Configure SUPABASE_URL e SUPABASE_KEY no arquivo .env"
    )

supabase: Client = create_client(url, chave)
