import os
import sys
import datetime

# Configura la ruta relativa a tu vault dentro del proyecto
VAULT_PATH = "./docs/_Log"
TODAY = datetime.datetime.now().strftime("%Y-%m-%d")
LOG_FILE = os.path.join(VAULT_PATH, f"Sesion_{TODAY}.md")

def ensure_dir():
    if not os.path.exists(VAULT_PATH):
        os.makedirs(VAULT_PATH)

def log_entry(file_path, action_type, status="green", impact="low"):
    ensure_dir()
    
    # Header si es nuevo
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'w', encoding='utf-8') as f:
            f.write(f"# Bitácora Sesión {TODAY}\n\n")

    time_now = datetime.datetime.now().strftime("%H:%M")
    
    # Formato YAML compatible con Dataview
    # Nota: No usamos ```yaml por entrada individual. 
    # Usamos una lista YAML plana para que Dataview la parsee como un todo.
    entry = f"""- time: "{time_now}"
  file: "{file_path}"
  action: "{action_type}"
  status: "{status}"
  impact: "{impact}"
"""
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(entry)

if __name__ == "__main__":
    # Uso: python scribe.py <archivo> <tipo> [estado] [impacto]
    if len(sys.argv) >= 3:
        file_arg = sys.argv[1]
        action_arg = sys.argv[2]
        status_arg = sys.argv[3] if len(sys.argv) > 3 else "green"
        impact_arg = sys.argv[4] if len(sys.argv) > 4 else "low"
        
        log_entry(file_arg, action_arg, status_arg, impact_arg)
        print("✅ Log registrado en Obsidian")
    else:
        print("Uso: python scribe.py <archivo> <tipo> [estado] [impacto]")