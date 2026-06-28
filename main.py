from fastapi import FastAPI
from app.api.routes import router as api_router

app = FastAPI(
    title="E-commerce Multi-Agent API",
    description="Hệ thống Agent vận hành bằng LangGraph và FastAPI",
    version="1.0.0"
)

# Đăng ký các API routes
app.include_router(api_router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    # Lệnh chạy: python main.py
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)