from flask import Flask, render_template, request, session, redirect
import mysql.connector

app = Flask(__name__)
app.secret_key = "my-secret-key"


# -----------------------------------
# MySQL Database Connection
# -----------------------------------

def get_db_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Guhan@05",
        database="member_challenge"
    )

    return connection


# -----------------------------------
# Home Page
# -----------------------------------

@app.route("/")
def home():

    return render_template("index.html")


# -----------------------------------
# Registration
# -----------------------------------

@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name")
    age = request.form.get("age")
    email = request.form.get("email")
    password = request.form.get("password")

    try:

        connection = get_db_connection()

        cursor = connection.cursor()

        query = """
            INSERT INTO users
            (name, age, email, password_hash)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            name,
            age,
            email,
            password
        )

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

        return """
        <h1>Registration Successful!</h1>

        <p>Your account has been created.</p>

        <a href="/login">Go to Login</a>
        """

    except mysql.connector.Error as error:

        return f"""
        <h1>Registration Failed</h1>

        <p>{error}</p>

        <a href="/">Go Back</a>
        """


# -----------------------------------
# Login Page
# -----------------------------------

@app.route("/login")
def login_page():

    return render_template("login.html")


# -----------------------------------
# Login Processing
# -----------------------------------

@app.route("/login", methods=["POST"])
def login():

    email = request.form.get("email")
    password = request.form.get("password")

    try:

        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT *
            FROM users
            WHERE email = %s
        """

        cursor.execute(query, (email,))

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        # User doesn't exist
        if user is None:

            return """
            <h1>Login Failed</h1>

            <p>Invalid Gmail or password.</p>

            <a href="/login">Try Again</a>
            """

        # Check password
        if password != user["password_hash"]:

            return """
            <h1>Login Failed</h1>

            <p>Invalid Gmail or password.</p>

            <a href="/login">Try Again</a>
            """

        # Login successful
        # Login successful

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]

        return redirect("/challenge")
       

    except mysql.connector.Error as error:

        return f"""
        <h1>Database Error</h1>

        <p>{error}</p>

        <a href="/login">Go Back</a>
        """

# -----------------------------------
# Challenge Page
# -----------------------------------

@app.route("/challenge")
def challenge():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
    "challenge.html",
    user_name=session["user_name"]
)



# -----------------------------------
# Start Flask
# -----------------------------------

if __name__ == "__main__":

    app.run(debug=True)
