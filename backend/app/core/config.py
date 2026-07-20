from __future__ import annotations

import os
from dataclasses import dataclass

_repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
_is_serverless = os.environ.get("VERCEL") == "1" or os.environ.get("AWS_LAMBDA_FUNCTION_NAME") is not None or not os.access(_repo_root, os.W_OK)
_storage_dir = os.path.join("/tmp", "crackvision_storage") if _is_serverless else os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "storage"))
_weights_dir = os.path.join("/tmp", "weights") if _is_serverless else os.path.abspath(os.path.join(_repo_root, "weights"))


@dataclass(frozen=True)
class Settings:
    # Paths
    repo_root: str = _repo_root
    storage_dir: str = _storage_dir
    db_path: str = os.path.join(_storage_dir, "road_health.sqlite3")
    weights_dir: str = _weights_dir

    # Model
    default_weights: str = os.path.abspath(
        os.path.join(_repo_root, "weights", "best.pt")
    )
    image_size: int = 448
    conf_thresh: float = 0.5


settings = Settings()

