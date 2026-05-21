from flask import Flask, render_template, request, redirect, session
import mysql.connector
import re

app = Flask(__name__)
 
app.secret_key = "secretkey"


# DATABASE CONNECTION 
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="JK07@aps",
        database="login_db"
    )

    # BUFFERED CURSOR FIXES "Unread result found"
    cursor = db.cursor(buffered=True)

    print("MySQL Connected Successfully")

except mysql.connector.Error as err:
    print("Error:", err)


#  HOME PAGE 
@app.route('/')
def home():
    return render_template('login.html')


#  SIGNUP PAGE 
@app.route('/signup')
def signup():
    return render_template('signup.html')


# - DASHBOARD 
@app.route('/dashboard')
def dashboard():

    # CHECK LOGIN SESSION
    if 'user' in session:

        return render_template(
            'dashboard.html',
            user=session['user']
        )

    return redirect('/')


#  LOGOUT
@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/')


# LOGIN 
@app.route('/login', methods=['POST'])
def login():

    user_id = request.form['user_id']
    password = request.form['password']

    # EMPTY FIELD CHECK
    if user_id == "" or password == "":

        return """
        <script>
            alert("Please fill all fields");
            window.location.href='/';
        </script>
        """

    # LOGIN QUERY
    query = """
    SELECT * FROM user_details
    WHERE user_id=%s AND password=%s
    """

    values = (user_id, password)

    cursor.execute(query, values)

    user = cursor.fetchone()

    # LOGIN SUCCESS
    if user:

        session['user'] = user[1]

        return """
        <script>
            alert("Login Successful");
            window.location.href='/dashboard';
        </script>
        """

    # INVALID LOGIN
    else:

        return """
        <script>
            alert("Invalid User ID or Password\\nClick Signup if not registered");
            window.location.href='/';
        </script>
        """


#  REGISTER or RESISTER NEW USER
@app.route('/register', methods=['POST'])
def register():

    name = request.form['name']
    user_id = request.form['user_id']
    email = request.form['email']
    password = request.form['password']
    re_password = request.form['re_password']

    # EMPTY FIELD CHECK
    if name == "" or user_id == "" or email == "" or password == "" or re_password == "":

        return """
        <script>
            alert("Please fill all fields");
            window.location.href='/signup';
        </script>
        """

    # EMAIL VALIDATION
    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if not re.match(email_pattern, email):

        return """
        <script>
            alert("Invalid Email Format");
            window.location.href='/signup';
        </script>
        """

    # PASSWORD LENGTH CHECK
    if len(password) < 8:

        return """
        <script>
            alert("Password must be at least 8 characters");
            window.location.href='/signup';
        </script>
        """

    # PASSWORD MATCH CHECK
    if password != re_password:

        return """
        <script>
            alert("Passwords do not match");
            window.location.href='/signup';
        </script>
        """

    # CHECK EXISTING USER
    check_query = """
    SELECT * FROM user_details
    WHERE user_id=%s OR email=%s
    """

    values = (user_id, email)

    cursor.execute(check_query, values)

    existing_user = cursor.fetchone()

    # USER EXISTS
    if existing_user:

        return """
        <script>
            alert("User Already Exists");
            window.location.href='/signup';
        </script>
        """

    # INSERT NEW USER
    insert_query = """
    INSERT INTO user_details
    (name, user_id, email, password)
    VALUES(%s, %s, %s, %s)
    """

    values = (
        name,
        user_id,
        email,
        password
    )

    cursor.execute(insert_query, values)

    db.commit()

    # SIGNUP SUCCESS
    return """
    <script>
        alert("User Registered Successfully");
        window.location.href='/';
    </script>
    """


# ---------------- RUN APP ----------------
if __name__ == '__main__':
    app.run(debug=True)