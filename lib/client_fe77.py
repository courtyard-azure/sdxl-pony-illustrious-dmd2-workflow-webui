# SDXL PONY ILLUSTRIOUS DMD2 Workflow By (v3.9.2) — Portable CUDA / FP8 Inference Launcher (build fe7788b0)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "SDXL PONY ILLUSTRIOUS DMD2 Workflow By",
    "version": "v3.9.2",
    "build_id": "fe7788b0",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7874,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
