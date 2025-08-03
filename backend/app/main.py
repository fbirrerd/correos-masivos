# app/main.py

from fastapi import FastAPI
from app.database import Base, engine
from app.routers import (
    campaigns, clients, users, smtps, emails, recipients, versions, tracking, admin_users
)

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(clients.router, prefix="/clients", tags=["Clientes"])
app.include_router(users.router, prefix="/users", tags=["Usuarios"])
app.include_router(smtps.router, prefix="/smtps", tags=["SMTP"])
app.include_router(campaigns.router, prefix="/campaigns", tags=["Campañas"])
app.include_router(emails.router, prefix="/emails", tags=["Emails"])
app.include_router(recipients.router, prefix="/recipients", tags=["Destinatarios"])
app.include_router(versions.router, prefix="/versions", tags=["Versiones HTML"])
app.include_router(tracking.router, prefix="/tracking", tags=["Tracking"])
app.include_router(admin_users.router, prefix="/admin", tags=["Administración"])
