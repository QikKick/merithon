# src/io_utils.py
import pandas as pd
from sqlalchemy import create_engine

def get_engine(dsn: str):
    return create_engine(dsn, pool_pre_ping=True)

def load_raw_frames(engine):
    q_students      = "select * from public.students"
    q_courses       = "select * from public.courses"
    q_courses_tasks = "select * from public.courses_tasks"
    q_activity      = "select * from public.activity_log"
    q_task_marks    = "select * from public.task_marks"
    q_final_marks   = "select * from public.final_marks"

    return {
        'students':      pd.read_sql(q_students, engine),
        'courses':       pd.read_sql(q_courses, engine),
        'courses_tasks': pd.read_sql(q_courses_tasks, engine),
        'activity_log':  pd.read_sql(q_activity, engine),
        'task_marks':    pd.read_sql(q_task_marks, engine),
        'final_marks':   pd.read_sql(q_final_marks, engine),
    }