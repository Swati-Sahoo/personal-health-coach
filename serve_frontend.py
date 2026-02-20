import os
import sys
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

# Ensure src is in the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

app = FastAPI()

# Allow CORS for local frontend-backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include backend API routes
from src.main import app as backend_app
for route in backend_app.routes:
    app.router.routes.append(route)

# Serve the frontend static files at /frontend
frontend_path = os.path.join(os.path.dirname(__file__), "frontend")
app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("serve_frontend:app", host="0.0.0.0", port=3000, reload=True)
