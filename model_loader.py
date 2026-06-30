# model_loader.py
import torch
from diffusers import StableVideoDiffusionPipeline

def load_svd():
    pipe = StableVideoDiffusionPipeline.from_pretrained(
        "stabilityai/stable-video-diffusion-img2vid",
        torch_dtype=torch.float32
    )
    pipe.enable_model_cpu_offload()
    return pipe
