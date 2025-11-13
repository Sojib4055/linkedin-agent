from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.routes import router
from src.config import validate_config

app = FastAPI(
    title="LinkedIn Post Generator API",
    version="1.0.0",
)

# Allow frontend (and others) to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # in production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Validate configuration at startup
@app.on_event("startup")
def startup_event():
    validate_config()

# API routes (backend)
app.include_router(router, prefix="/api", tags=["generate"])

# Serve static frontend from / (root) using the "web" folder
# So visiting http://127.0.0.1:8000 will load web/index.html
app.mount("/", StaticFiles(directory="web", html=True), name="static")
