# src/features.py
import numpy as np
import pandas as pd

def build_first_mark(merged: pd.DataFrame) -> pd.DataFrame:
    m = merged.copy()
    m['deadline']    = pd.to_datetime(m['deadline'], errors='coerce')
    m['submit_time'] = pd.to_datetime(m['submit_time'], errors='coerce')

    if 'late' not in m.columns:
        m['late'] = np.where(
            m['deadline'].notna() & m['submit_time'].notna() & (m['submit_time'] > m['deadline']), 1.0,
            np.where(m['deadline'].notna() & m['submit_time'].notna(), 0.0, np.nan)
        )

    if 'last_minute_submit_24h' not in m.columns:
        m['last_minute_submit_24h'] = np.where(
            m['deadline'].notna() & m['submit_time'].notna(),
            ((m['deadline'] - m['submit_time']).dt.total_seconds() / 3600.0) < 24,
            np.nan
        ).astype(float)

    if 'time_until_deadline' not in m.columns:
        m['time_until_deadline'] = np.where(
            m['deadline'].notna() & m['submit_time'].notna(),
            (m['deadline'] - m['submit_time']).dt.total_seconds() / 3600.0,
            np.nan
        )

    keep = ['student_id','course_id','deadline','mark','late','last_minute_submit_24h','time_until_deadline']
    keep = [c for c in keep if c in m.columns]

    first = (m.sort_values('deadline')
               .groupby(['student_id','course_id'], dropna=True)
               .first()[keep[2:]]
               .reset_index())

    return first.rename(columns={
        'mark':'first_mark',
        'last_minute_submit_24h':'first_last_minute',
        'time_until_deadline':'first_buffer_h'
    })

def build_early_feats(merged: pd.DataFrame, K: int) -> pd.DataFrame:
    cols = ['student_id','course_id','deadline','late','last_minute_submit_24h','time_until_deadline','mark','weight']
    cols = [c for c in cols if c in merged.columns]
    x = merged[cols].copy()
    x['deadline'] = pd.to_datetime(x['deadline'], errors='coerce')
    x = x.sort_values(['student_id','course_id','deadline'])
    x['early_rank'] = x.groupby(['student_id','course_id']).cumcount() + 1
    e = x[x['early_rank'] <= K].copy()

    feats = (e.groupby(['student_id','course_id'], dropna=True)
               .agg({
                    'late':'mean',
                    'last_minute_submit_24h':'mean',
                    'time_until_deadline':'mean',
                    'mark':['mean','min','max'],
                    'early_rank':'max'
               }))

    feats.columns = ['_'.join([a,b]).strip('_') for a,b in feats.columns.to_flat_index()]
    feats = feats.rename(columns={
        'late_mean': f'early_late_rate_{K}',
        'last_minute_submit_24h_mean': f'early_last_minute_rate_{K}',
        'time_until_deadline_mean': f'early_avg_buffer_h_{K}',
        'mark_mean': f'early_mark_mean_{K}',
        'mark_min':  f'early_mark_min_{K}',
        'mark_max':  f'early_mark_max_{K}',
        'early_rank_max': f'early_n_{K}'
    }).reset_index()

    return feats