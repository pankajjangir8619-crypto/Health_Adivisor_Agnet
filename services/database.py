import sqlite3
from pathlib import Path

DB = Path(__file__).resolve().parent.parent / "health_advisor.db"

def connect():
    return sqlite3.connect(DB)

def init_db():
    con = connect()
    con.execute("""CREATE TABLE IF NOT EXISTS profile (
        id INTEGER PRIMARY KEY, name TEXT, age TEXT, weight TEXT, height TEXT,
        condition TEXT, goal TEXT, diet TEXT, allergies TEXT
    )""")
    con.execute("""CREATE TABLE IF NOT EXISTS meals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        meal TEXT, calories REAL, protein REAL, carbs REAL, fat REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")
    if con.execute("SELECT COUNT(*) FROM profile").fetchone()[0] == 0:
        con.execute("INSERT INTO profile VALUES (1,'User','','','','','','','')")
    con.commit()
    con.close()

def save_profile(d):
    con = connect()
    con.execute("""UPDATE profile SET name=?, age=?, weight=?, height=?,
        condition=?, goal=?, diet=?, allergies=? WHERE id=1""",
        tuple(d.get(k,"") for k in ["name","age","weight","height","condition","goal","diet","allergies"]))
    con.commit(); con.close()

def get_profile():
    con = connect()
    row = con.execute("SELECT name,age,weight,height,condition,goal,diet,allergies FROM profile WHERE id=1").fetchone()
    con.close()
    keys = ["name","age","weight","height","condition","goal","diet","allergies"]
    return dict(zip(keys,row))

def log_meal(d):
    con = connect()
    con.execute("INSERT INTO meals(meal,calories,protein,carbs,fat) VALUES(?,?,?,?,?)",
                (d.get("meal",""),d.get("calories",0),d.get("protein",0),d.get("carbs",0),d.get("fat",0)))
    con.commit(); con.close()

def get_meals():
    con = connect()
    rows = con.execute("SELECT meal,calories,protein,carbs,fat,created_at FROM meals ORDER BY id DESC").fetchall()
    con.close()
    return rows
