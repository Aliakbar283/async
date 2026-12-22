import os
from pathlib import Path
import psycopg2
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)




def connection():
    try:
        conn = psycopg2.connect(
            dbname="taskmanager_db", 
            host="localhost", 
            user="postgres", 
            password= os.getenv("PASSWORD_DB"), 
            port="5432"
        )
        return conn
    except Exception as error:
        print(f"Error in connection: {error}")
   

def create_table():
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE if not exists Task(
                id serial primary key,
                title varchar(100),
                caption text,
                created_at timestamp default now(),
                status boolean default false 
            );
                    """)
    except Exception as error:
        print(f"Error in creaate table {error}")
    finally:
        conn.commit()
        cur.close()
        conn.close()




def create_task(title, caption):
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO task (title, caption) Values
        (%s, %s)
        """, (title, caption))
        return True
    except Exception as error:
        print(f"Error in create task {error}")
        return False
    finally:
        conn.commit()
        cur.close()
        conn.close()


def show_task():
    try:
        conn = connection()
        cur = conn.cursor()
        cur.execute("""
        select * from task
        """, )
        tasks = cur.fetchall()
        return tasks
    except Exception as error:
        print(f"Error in create task {error}")
        return False
    finally:
        conn.commit()
        cur.close()
        conn.close()
        
def get_task_by_id(task_id):
    try:
        conn = connection()
        cur = conn.cursor()

        cur.execute(
                "SELECT id, title, caption, created_at, status FROM task WHERE id = %s;",
                (task_id,),
            )
        return cur.fetchone()
    except Exception as error:
        print(f"Error in get task by id: {error}")
        return None
    finally:
        conn.close()

def update_task(task_id, title, caption, status):
    conn = connection()
    cur = conn.cursor()
    try:
        cur.execute(
                """
                UPDATE task
                SET title = %s, caption = %s, status = %s
                WHERE id = %s;
                """,
                (title, caption, status, task_id),
            )
        return cur.rowcount > 0
    except Exception as error:
        print(f"Error in update task: {error}")
        return False
    finally:
        conn.close()
        
def delete_task(task_id):
    conn = connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM task WHERE id = %s;", (task_id,))
        return cur.rowcount > 0
    except Exception as error:
        print(f"Error in delete task: {error}")
        return False
    finally:
        conn.close()
        
