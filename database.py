from sqlalchemy import create_engine
import pandas as pd

# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:babysql@localhost:5432/Cart2insights_db"
)

# Function to execute SQL queries
def run_query(query):

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df