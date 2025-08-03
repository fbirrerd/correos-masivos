from sqlalchemy import (
    Column, Integer, String, Boolean, Text, DateTime,
    ForeignKey, JSON
)
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Client(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    contact_email = Column(String(255))
    active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    campaigns = relationship("Campaign", back_populates="client")

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    name = Column(String(255))
    subscribed = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    emails = relationship("Email", back_populates="user")

class SMTP(Base):
    __tablename__ = 'smtps'
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    host = Column(String(255), nullable=False)
    port = Column(Integer, default=587)
    username = Column(String(255), nullable=False)
    password = Column(Text, nullable=False)
    daily_limit = Column(Integer, default=500)
    used_today = Column(Integer, default=0)
    active = Column(Boolean, default=True)
    last_reset = Column(DateTime, default=datetime.utcnow)
    emails = relationship("Email", back_populates="smtp")

class Campaign(Base):
    __tablename__ = 'campaigns'
    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey('clients.id'))
    title = Column(String(255))
    subject = Column(String(255))
    html_file = Column(String(255))
    xml_file = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    scheduled_at = Column(DateTime)
    sent = Column(Boolean, default=False)
    client = relationship("Client", back_populates="campaigns")
    versions = relationship("CampaignVersion", back_populates="campaign")
    recipients = relationship("CampaignRecipient", back_populates="campaign")
    emails = relationship("Email", back_populates="campaign")

class CampaignVersion(Base):
    __tablename__ = 'campaign_versions'
    id = Column(Integer, primary_key=True)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    version_number = Column(Integer, nullable=False)
    html_file = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=False)
    campaign = relationship("Campaign", back_populates="versions")

class CampaignRecipient(Base):
    __tablename__ = 'campaign_recipients'
    id = Column(Integer, primary_key=True)
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    email = Column(String(255), nullable=False)
    name = Column(String(255))
    custom_params = Column(JSON)
    email_id = Column(Integer, ForeignKey('emails.id'))
    campaign = relationship("Campaign", back_populates="recipients")
    email_ref = relationship("Email", foreign_keys=[email_id])

class Email(Base):
    __tablename__ = 'emails'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    campaign_id = Column(Integer, ForeignKey('campaigns.id'))
    smtp_id = Column(Integer, ForeignKey('smtps.id'))
    subject = Column(String(255))
    body = Column(Text)
    status = Column(String(20), default='pending')
    error_message = Column(Text)
    sent_at = Column(DateTime)
    user = relationship("User", back_populates="emails")
    campaign = relationship("Campaign", back_populates="emails")
    smtp = relationship("SMTP", back_populates="emails")
    logs = relationship("EmailLog", back_populates="email")
    tracking = relationship("EmailTracking", back_populates="email", uselist=False)

class EmailLog(Base):
    __tablename__ = 'email_logs'
    id = Column(Integer, primary_key=True)
    email_id = Column(Integer, ForeignKey('emails.id'))
    log_time = Column(DateTime, default=datetime.utcnow)
    log_type = Column(String(50))
    message = Column(Text)
    email = relationship("Email", back_populates="logs")

class EmailTracking(Base):
    __tablename__ = 'email_tracking'
    id = Column(Integer, primary_key=True)
    email_id = Column(Integer, ForeignKey('emails.id'))
    opened = Column(Boolean, default=False)
    opened_at = Column(DateTime)
    clicked = Column(Boolean, default=False)
    clicked_at = Column(DateTime)
    click_url = Column(Text)
    email = relationship("Email", back_populates="tracking")

class AdminUser(Base):
    __tablename__ = 'admin_users'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
