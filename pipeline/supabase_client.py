from supabase import create_client
from config import SUPABASE_URL, SUPABASE_KEY

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def upsert_metrics(metrics):
    # metrics: dict with keys matching your dashboard_metrics table
    response = supabase.table("dashboard_metrics").upsert(metrics).execute()
    return response 