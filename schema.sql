PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(80) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL DEFAULT 'admin',
    created_at DATETIME NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_users_username
ON users (username);

CREATE TABLE IF NOT EXISTS units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    block VARCHAR(20) NOT NULL,
    number VARCHAR(20) NOT NULL,
    fraction FLOAT NOT NULL DEFAULT 1.0,
    parking_spots INTEGER NOT NULL DEFAULT 0,
    notes TEXT,
    CONSTRAINT uq_unit_block_number UNIQUE (block, number)
);

CREATE TABLE IF NOT EXISTS residents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(120) NOT NULL,
    cpf VARCHAR(20) UNIQUE,
    phone VARCHAR(30),
    email VARCHAR(120),
    is_owner BOOLEAN NOT NULL DEFAULT 0,
    active BOOLEAN NOT NULL DEFAULT 1,
    unit_id INTEGER NOT NULL,
    FOREIGN KEY(unit_id) REFERENCES units (id)
);

CREATE INDEX IF NOT EXISTS ix_residents_name
ON residents (name);

CREATE TABLE IF NOT EXISTS fees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description VARCHAR(120) NOT NULL,
    reference_month VARCHAR(7) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    due_date DATE NOT NULL,
    paid_at DATE,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDENTE',
    unit_id INTEGER NOT NULL,
    FOREIGN KEY(unit_id) REFERENCES units (id)
);

CREATE INDEX IF NOT EXISTS ix_fees_reference_month
ON fees (reference_month);

CREATE TABLE IF NOT EXISTS occurrences (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(140) NOT NULL,
    description TEXT NOT NULL,
    category VARCHAR(60) NOT NULL DEFAULT 'GERAL',
    status VARCHAR(30) NOT NULL DEFAULT 'ABERTA',
    created_at DATETIME NOT NULL,
    resolved_at DATETIME,
    unit_id INTEGER,
    FOREIGN KEY(unit_id) REFERENCES units (id)
);

CREATE TABLE IF NOT EXISTS visitors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(120) NOT NULL,
    document VARCHAR(40),
    vehicle_plate VARCHAR(20),
    entry_at DATETIME NOT NULL,
    exit_at DATETIME,
    unit_id INTEGER NOT NULL,
    FOREIGN KEY(unit_id) REFERENCES units (id)
);
