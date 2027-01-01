CREATE TABLE employees (
    employee_id TEXT PRIMARY KEY,
    last_name TEXT NOT NULL,
    first_name TEXT NOT NULL,
    join_date DATE NOT NULL,
    leave_date DATE
);

CREATE TABLE study_logs (
    source_row_id TEXT PRIMARY KEY,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(), 
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    cert_name TEXT NOT NULL,
    study_category TEXT NOT NULL CHECK (study_category IN ('業務中', '業務外', '休日')),
    employee_id TEXT NOT NULL REFERENCES employees(employee_id) ON DELETE RESTRICT,
    study_date DATE NOT NULL,
    material TEXT NOT NULL,
    duration_minutes INT NOT NULL CHECK (duration_minutes > 0 AND duration_minutes <= 1440),
    questions_attempted INT CHECK (questions_attempted >= 0),
    score_pct NUMERIC(5,2) CHECK (score_pct BETWEEN 0 AND 100),
    topics TEXT[] NOT NULL,
    notes TEXT
);
