from __future__ import annotations

import os
import sys

# Ensure repository root and backend directory are in Python path for serverless imports
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.app.main import app
