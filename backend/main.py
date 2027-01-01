import os
from dotenv import load_dotenv
import psycopg
from fastapi import FastAPI
from psycopg.rows import dict_row
from datetime import date
from typing import Literal, Optional
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException
from psycopg.errors import ForeignKeyViolation


# Env def
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set. Check your .env file.")


# READ PATH
app = FastAPI()
@app.get("/health")
def health_check():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("SELECT 1;")
    return {"status": "ok", "database": "connected"}

@app.get("/api/v1/study-logs")
def get_study_logs():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute("SELECT * FROM v_study_logs_analytics;")
            rows = cur.fetchall()
    return rows

# WRITE PATH
class StudyLogCreate(BaseModel):
    source_row_id       : str               = Field(..., min_length=1, max_length=100)
    employee_id         : str               = Field(..., min_length=3)
    cert_name           : str
    material            : str
    topics              : list[str]
    study_category      : Literal["業務中", "業務外", "休日"]
    study_date          : date
    duration_minutes    : int               = Field(..., gt=0, le=1440)
    questions_attempted : Optional[int]     = Field(default=None, ge=0)
    score_pct           : Optional[float]   = Field(default=None, ge=0, le=100)
    notes               : Optional[str]     = Field(default=None, max_length=2000)


@app.post("/api/v1/study-logs")
def upsert_study_log(log: StudyLogCreate):
    try:
        with psycopg.connect(DATABASE_URL) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO study_logs (
                        source_row_id, cert_name, study_category, employee_id,
                        study_date, material, duration_minutes,
                        questions_attempted, score_pct, topics, notes
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)  
                    ON CONFLICT (source_row_id) DO UPDATE
                    SET
                        duration_minutes    = EXCLUDED.duration_minutes,
                        questions_attempted = EXCLUDED.questions_attempted,
                        score_pct           = EXCLUDED.score_pct,
                        topics              = EXCLUDED.topics,
                        notes               = EXCLUDED.notes,
                        updated_at          = NOW();
                    """,
                    (
                        log.source_row_id,
                        log.cert_name, 
                        log.study_category, 
                        log.employee_id, 
                        log.study_date, 
                        log.material, 
                        log.duration_minutes, 
                        log.questions_attempted, 
                        log.score_pct, 
                        log.topic, 
                        log.notes
                    )
                )
    except ForeignKeyViolation:
        raise HTTPException(
            status_code=400,
            detail=f"Employee '{log.employee_id}' does not exist."
        )
    
    return {"status": "upserted", "source_row_id": log.source_row_id}