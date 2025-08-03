-- ============================
-- Base de datos de mailing
-- ============================

-- 🔹 Clientes del sistema
CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    contact_email VARCHAR(255),
    active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 🔹 Usuarios (opcional, si se quiere almacenar aparte de XML)
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    subscribed BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 🔹 Cuentas SMTP
CREATE TABLE smtps (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    host VARCHAR(255) NOT NULL,
    port INT NOT NULL DEFAULT 587,
    username VARCHAR(255) NOT NULL,
    password TEXT NOT NULL,
    daily_limit INT DEFAULT 500,
    used_today INT DEFAULT 0,
    active BOOLEAN DEFAULT TRUE,
    last_reset TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 🔹 Campañas
CREATE TABLE campaigns (
    id SERIAL PRIMARY KEY,
    client_id INT REFERENCES clients(id) ON DELETE SET NULL,
    title VARCHAR(255),
    subject VARCHAR(255),
    html_file VARCHAR(255),
    xml_file VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    scheduled_at TIMESTAMP,
    sent BOOLEAN DEFAULT FALSE
);

-- 🔹 Versiones HTML de campaña
CREATE TABLE campaign_versions (
    id SERIAL PRIMARY KEY,
    campaign_id INT REFERENCES campaigns(id) ON DELETE CASCADE,
    version_number INT NOT NULL,
    html_file VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT FALSE
);

-- 🔹 Destinatarios por campaña
CREATE TABLE campaign_recipients (
    id SERIAL PRIMARY KEY,
    campaign_id INT REFERENCES campaigns(id) ON DELETE CASCADE,
    email VARCHAR(255) NOT NULL,
    name VARCHAR(255),
    custom_params JSONB,
    email_id INT REFERENCES emails(id) ON DELETE SET NULL
);

-- 🔹 Registro de envíos
CREATE TABLE emails (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    campaign_id INT REFERENCES campaign_
