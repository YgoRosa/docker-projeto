import redis, psycopg2
from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    r = redis.Redis(host="cache", port=6379)
    r.incr("visitas")
    visitas = r.get("visitas").decode()

    conn = psycopg2.connect(
        host="db", user="postgres", password="123", dbname="postgres"
    )
    cur = conn.cursor()
    cur.execute("SELECT NOW();")
    ts = cur.fetchone()[0]

    return {"visitas": visitas, "timestamp": str(ts)}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)