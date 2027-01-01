CREATE OR REPLACE VIEW v_study_logs_analytics AS
SELECT
    e.employee_id,
    s.source_row_id, 
    e.join_date, 
    s.study_date, 
    s.cert_name, 
    s.study_category, 
    s.material, 
    s.topics, 
    s.duration_minutes, 
    s.questions_attempted, 
    s.score_pct, 
    s.notes,
    (s.study_date - e.join_date + 1 ) AS training_day,
    (s.study_date - MIN(s.study_date) OVER (PARTITION BY s.employee_id, s.cert_name) + 1) AS cert_study_day,
    ROUND(s.duration_minutes / 60.0, 2) AS duration_hours

FROM study_logs s 
JOIN employees e ON s.employee_id = e.employee_id