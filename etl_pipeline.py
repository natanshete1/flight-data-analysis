import pandas as pd
from sqlalchemy import create_engine
import os

# 1. הגדרות
CSV_FILE = 'flights.csv'  # וודא שהקובץ נמצא באותה תיקייה
DB_NAME = 'flights_data.db'


def load_data_to_db():
    print(f"--- Starting Data Ingestion Process ---")

    # בדיקה שהקובץ קיים
    if not os.path.exists(CSV_FILE):
        print(f"Error: {CSV_FILE} not found. Please download it from Kaggle.")
        return

    # יצירת מנוע (Engine) של SQLAlchemy
    # המבנה הוא: sqlite:///filename.db
    engine = create_engine(f'sqlite:///{DB_NAME}')

    print("Reading CSV file... (this might take a moment)")
    # אנו קוראים רק 100,000 שורות כדי שהפרויקט ירוץ מהר למטרות לימוד
    # בפרויקט אמיתי היינו טוענים הכל או משתמשים ב-Chunks
    df = pd.read_csv(CSV_FILE, low_memory=False).head(100000)

    print(f"Data Loaded into Memory. Shape: {df.shape}")

    # Data Verification (חלק מהמשימה - בדיקה ראשונית לפני DB)
    print("\n--- Verification Sample ---")
    print(df.columns.tolist())

    # שמירה לתוך הדאטה בייס
    print("\nSaving to SQLite Database...")
    # if_exists='replace' -> אם הטבלה קיימת, הוא ימחוק ויצור חדשה
    df.to_sql('flights', con=engine, if_exists='replace', index=False)

    print(f"Success! Database created at {DB_NAME}")


if __name__ == "__main__":
    load_data_to_db()