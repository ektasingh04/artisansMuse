import os
import shutil
import uuid
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# --- 1. SETUP THE APPLICATION ---

app = FastAPI()

# This is important for a hackathon: it allows your frontend (running on a different port)
# to communicate with this backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Create directories to store files
# NOTE: For a real app, you'd use a cloud storage bucket like Google Cloud Storage.
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


# --- 2. DEFINE THE CORE AI PIPELINE ENDPOINT ---

@app.post("/create-video")
async def create_video(audio: UploadFile = File(...), image: UploadFile = File(...)):
    """
    This endpoint takes an audio file and an image, runs them through our
    Google Cloud AI pipeline, and returns a generated video.
    """
    try:
        # Save uploaded files with unique names to avoid conflicts
        audio_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}.wav")
        image_path = os.path.join(UPLOAD_DIR, f"{uuid.uuid4()}.jpg")

        with open(audio_path, "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)
        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        # --- PHASE 2: THE AI PIPELINE ---
        
        # TODO: Step 2.1 - Transcribe Audio with Google Speech-to-Text
        # transcribed_text = transcribe_audio(audio_path)
        transcribed_text = "Placeholder: The audio has been transcribed."
        print(f"1. Transcribed Text: {transcribed_text}")
        
        # TODO: Step 2.2 - Generate Script with Vertex AI (Gemini)
        # video_script = generate_script(transcribed_text)
        video_script = "Placeholder: This is the generated video script."
        print(f"2. Generated Script: {video_script}")
        
        # TODO: Step 2.3 - Generate Voiceover with Google Text-to-Speech
        # voiceover_path = generate_voiceover(video_script)
        voiceover_path = "placeholder_voiceover.mp3"
        print(f"3. Generated Voiceover at: {voiceover_path}")

        # TODO: Step 2.4 - Assemble Video with FFmpeg
        # final_video_path = assemble_video(image_path, voiceover_path)
        final_video_path = "placeholder_final_video.mp4"
        print(f"4. Assembled final video at: {final_video_path}")
        
        # For the hackathon, you'll eventually return the final video file.
        # For now, we return a JSON confirming the steps.
        return {
            "status": "Pipeline executed successfully (with placeholders)",
            "transcribed_text": transcribed_text,
            "video_script": video_script,
            "final_video_path": final_video_path
        }

    except Exception as e:
        # Return a detailed error if anything goes wrong
        raise HTTPException(status_code=500, detail=str(e))

# --- 3. RUN THE SERVER ---

# This allows you to run the file directly with `python main.py`
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)