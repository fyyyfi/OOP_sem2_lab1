-- Користувачі системи (квартиронаймачі та диспетчери)
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('tenant', 'dispatcher')),
    full_name VARCHAR(200) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Спеціалісти (електрики, сантехніки тощо)
CREATE TABLE IF NOT EXISTS specialists (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(200) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    is_available BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Заявки від квартиронаймачів
CREATE TABLE IF NOT EXISTS requests (
    id SERIAL PRIMARY KEY,
    tenant_id INTEGER NOT NULL REFERENCES users(id),
    work_type VARCHAR(100) NOT NULL,
    work_volume TEXT NOT NULL,
    preferred_time TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'assigned', 'done')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Бригади
CREATE TABLE IF NOT EXISTS teams (
    id SERIAL PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    request_id INTEGER REFERENCES requests(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Зв'язок бригада <-> спеціалісти
CREATE TABLE IF NOT EXISTS team_specialists (
    team_id INTEGER REFERENCES teams(id) ON DELETE CASCADE,
    specialist_id INTEGER REFERENCES specialists(id) ON DELETE CASCADE,
    PRIMARY KEY (team_id, specialist_id)
);

-- План робіт
CREATE TABLE IF NOT EXISTS work_plans (
    id SERIAL PRIMARY KEY,
    team_id INTEGER NOT NULL REFERENCES teams(id),
    request_id INTEGER NOT NULL REFERENCES requests(id),
    scheduled_time TIMESTAMP NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Тестові дані
INSERT INTO users (username, password, role, full_name) VALUES
    ('dispatcher1', 'hashed_pass', 'dispatcher', 'Іван Диспетчер'),
    ('tenant1', 'hashed_pass', 'tenant', 'Марія Коваль'),
    ('tenant2', 'hashed_pass', 'tenant', 'Петро Бондар');

INSERT INTO specialists (full_name, specialization) VALUES
    ('Олег Електрик', 'electrical'),
    ('Василь Сантехнік', 'plumbing'),
    ('Андрій Будівельник', 'construction'),
    ('Тетяна Електрик', 'electrical');