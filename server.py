import io
import uuid
from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse
from PIL import Image

from model_loader import load_svd

app = FastAPI()
pipe = load_svd()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/submit")
async def submit(image: UploadFile, prompt: str = Form(""), fps: int = Form(8)):
    img = Image.open(io.BytesIO(await image.read())).convert("RGB")

    # Generate video frames
    video_frames = pipe(img, num_frames=16).frames

    out_name = f"video_{uuid.uuid4().hex}.mp4"
    out_path = f"/app/{out_name}"

    # Save video
    import imageio
    imageio.mimsave(out_path, video_frames, fps=fps)

    return {"job_id": out_name}

@app.get("/download")
def download(job_id: str):
    return FileResponse(f"/app/{job_id}", media_type="video/mp4")
