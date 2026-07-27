from pathlib import Path


def ensure_folder(folder):
    """
    Create folder if it doesn't exist.
    """
    Path(folder).mkdir(parents=True, exist_ok=True)