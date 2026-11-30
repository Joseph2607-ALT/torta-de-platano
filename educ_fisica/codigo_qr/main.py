from pathlib import Path
from config.settings import *
from core.qr_generator import *
from core.url_builder import * 

def run(branch: str = "test", path: str = "/torta-de-platano/educ_fisica/index.html", filename: str | None = None) ->Path :
    target_url = build_target_url (
        base_url = BASE_URL,
        path = path,
        branch = branch,
        branch_map = BRANCH_MAP,
    )
    qr_name = filename or f"qr_{branch}.png"
    output_file = Path(OUTPUT_DIR) / qr_name

    saved_path = generate_qr(data = target_url, output_path = output_file)
    print(f"URL codificada: {target_url}")
    print(f"QR guardado en: {saved_path}")
    return saved_path

if __name__ == "__main__":
    run(branch="test", path="/torta-de-platano/educ_fisica/index.html")