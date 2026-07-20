import os
import torch
from ultralytics import YOLO
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from models.unet import UNet

# Auto-download weights if missing (for cloud deployment)
from app.services.weight_downloader import download_weights
from app.core.config import settings

_models_loaded = False
seg_model = None
det_model = None

def _resolve_weight_path(filename: str) -> str:
    local_path = os.path.join(BASE_DIR, "weights", filename)
    if os.path.exists(local_path) and os.path.getsize(local_path) > 10_000:
        return local_path
    return os.path.join(settings.weights_dir, filename)

def load_models():
    global seg_model, det_model, _models_loaded
    if _models_loaded:
        return
    _models_loaded = True

    # Ensure weights are available (downloads from GitHub Releases if missing)
    download_weights()
    
    seg_weights = _resolve_weight_path("best_segmentation.pt")
    det_weights = _resolve_weight_path("best_detection.pt")
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    
    # Load Segmentation Model (U-Net)
    if os.path.exists(seg_weights):
        seg_model = UNet(in_channels=3, out_channels=1).to(device)
        seg_model.load_state_dict(torch.load(seg_weights, map_location=device))
        seg_model.eval()
        print(f"Loaded Segmentation Model from {seg_weights} on {device}")
    else:
        print(f"Warning: Segmentation weights not found at {seg_weights}")
        seg_model = None
        
    # Load Detection Model (YOLOv8)
    if os.path.exists(det_weights):
        det_model = YOLO(det_weights)
        print(f"Loaded Detection Model from {det_weights}")
    else:
        print(f"Warning: Detection weights not found at {det_weights}. Downloading default yolov8n.pt for testing.")
        fallback_yolo = os.path.join(settings.weights_dir, "yolov8n.pt") if settings.weights_dir != os.path.join(BASE_DIR, "weights") else "yolov8n.pt"
        det_model = YOLO(fallback_yolo) # fallback for testing
