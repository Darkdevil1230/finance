from fastapi import FastAPI
from app.db.database import engine, Base
from app.models import user, financial_record
from app.routes import user_routes, record_routes
from app.routes import dashboard_routes
from app.routes import auth_routes
Base.metadata.create_all(bind=engine)
app=FastAPI()

app.include_router(user_routes.router)
app.include_router(record_routes.router)
app.include_router(dashboard_routes.router)
app.include_router(auth_routes.router)

