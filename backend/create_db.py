import pymysql

def create_db():
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='Mufida@123'
        )
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS job_recommendation_db")
        print("Database 'job_recommendation_db' checked/created successfully.")
        connection.close()
    except Exception as e:
        print(f"Error creating database: {e}")

if __name__ == "__main__":
    create_db()
