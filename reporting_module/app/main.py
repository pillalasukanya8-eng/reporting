from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import Base, engine
from app.routers.reporting_router import router as reporting_router

def include_routers(app):
    app.include_router(reporting_router)

def start_app():
    app = FastAPI(
        title="Reporting & Analytics Module",
        description="Employee, Department Productivity & AI Insights",
        version="1.0"
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    Base.metadata.create_all(bind=engine)
    include_routers(app)

    return app

app = start_app()
