from flask import Flask,request,render_template,redirect,flash,session,url_for
import sqlite3
from werkzeug.security import generate_password_hash,check_password_hash

app=Flask(__name__)
app.secret_key="your_secret_key_here"

#database setup
def init_db():
    conn=sqlite3.connect("users.db")
    c=conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
init_db()

#Home route
@app.route("/")
def home():
    return redirect(url_for("login"))

#register route
@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        username=request.form["username"]
        password=generate_password_hash(request.form["password"])
        try:
             conn=sqlite3.connect("users.db")
             c=conn.cursor()
             c.execute("INSERT INTO USERS(username,password) VALUES(?,?)",(username,password))
             conn.commit()
             conn.close()
             flash("Registration successful.Please login.")
             return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Username already exists.")
    return render_template("register.html")
#Login route
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username = ?",(username,))
        user=c.fetchone()
        conn.close()
        if user and check_password_hash(user[2],password):
            session["user_id"]=user[0]
            session["username"]=user[1]
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials.")
    return render_template("login.html")

#dashboard route(protected)
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        flash("pleasse login first")
        return redirect(url_for("login"))
    return render_template("dashboard.html",username=session["username"])

#logout route
@app.route("/logout")
def logout():
    session.clear()
    flash("you have been logged out")
    return redirect(url_for("login"))
if __name__=="__main__":
    app.run(debug=True)


        

