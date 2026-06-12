from flask import Flask, render_template, request
from ai_engine import generate_sql

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    question = request.form["question"]
    sql_query = generate_sql(question)
    return render_template("index.html", question=question, sql_query=sql_query)

if __name__ == "__main__":
    app.run(debug=True)