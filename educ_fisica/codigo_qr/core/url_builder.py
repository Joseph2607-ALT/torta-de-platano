from urllib.parse import urljoin

def build_target_url(base_url: str, path: str = "/", branch: str = "main", branch_map : dict | None = None) -> str:
    branch_map = branch_map or {}
    clean_base = base_url.rstrip("/") + "/"
    branch_segment = branch_map.get(branch, f"/{branch}" if branch and branch != "main" else "")
    clean_path = path.lstrip("/")

    combined = urljoin(clean_base, f"{branch_segment.strip('/')}/{clean_path}".strip("/"))
    return combined
