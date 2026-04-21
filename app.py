from flask import Flask, render_template, request, redirect, session, jsonify
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = "resume_secret_key"

# =========================
# Database Connection
# =========================
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="ai_resume_builder",
        auth_plugin='mysql_native_password'
    )

# =========================
# Home Page
# =========================
@app.route('/')
def home():
    return render_template('index.html')

# =========================
# Resume Builder
# =========================
@app.route('/resume_builder')
def resume_builder():
    return render_template('resume_builder.html')

# =========================
# Analyzer
@app.route('/analyzer')
def analyzer():
    return render_template('analyzer.html')

# =========================
# Courses
@app.route('/courses')
def courses_page():
    return render_template('courses.html')

@app.route('/unlock_courses')
def unlock_courses():
    if 'user_id' not in session:
        return redirect('/login')
    return render_template('unlock_courses.html')
# =========================
# Signup
# =========================
from flask import url_for

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        print("Form submitted")

        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        education = request.form.get('education')
        career_goal = request.form.get('career_goal')

        try:
            db = get_db_connection()
            cursor = db.cursor()

            # ✅ Check if email already exists
            cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
            existing_user = cursor.fetchone()

            if existing_user:
                return "⚠️ Email already registered. Try another."

            # ✅ Insert data
            query = """INSERT INTO users 
                       (name, email, password, phone, education, career_goal) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""

            cursor.execute(query, (name, email, password, phone, education, career_goal))
            db.commit()

            print("✅ Data inserted successfully")

            cursor.close()
            db.close()

            return redirect(url_for('login'))

        except Exception as e:
            print("❌ ERROR:", e)
            return f"Signup Failed: {e}"

    return render_template('signup.html')
# =========================
# Login
# =========================
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        try:
            db = get_db_connection()
            cursor = db.cursor()

            cursor.execute(
                "SELECT user_id, name FROM users WHERE email=%s AND password=%s",
                (email, password)
            )

            user = cursor.fetchone()

            cursor.close()
            db.close()

            if user:
                session['user_id'] = user[0]
                session['user'] = user[1]

                print("✅ Login successful")
                return redirect(url_for('dashboard'))
            else:
                print("❌ Invalid login")
                return render_template('login.html', error="Invalid email or password")

        except Exception as e:
            print("❌ LOGIN ERROR:", e)
            return f"Login Failed: {e}"

    return render_template('login.html')

# =========================
# Dashboard
# =========================
@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("SELECT course_name, module_completed, quiz_score FROM course_progress WHERE user_id=%s", (session['user_id'],))
        progress = cursor.fetchall()
        cursor.close()
        db.close()
        return render_template('dashboard.html', user=session['user'], progress=progress)
    return redirect('/login')



# =========================
# Mentor Portal
# =========================
@app.route('/mentors')
def mentors():
    return render_template('mentors.html')

# =========================
# Add Mentor
# =========================
@app.route('/add_mentor', methods=['POST'])
def add_mentor():
    name = request.form['name']
    email = request.form['email']
    skills = request.form['skills']
    experience = request.form['experience']
    bio = request.form['bio']
    rating = request.form['rating']
    price = request.form['price']

    # Handle photo upload
    photo = request.files['photo']
    filename = photo.filename
    if filename:
        upload_path = os.path.join("static/uploads", filename)
        os.makedirs(os.path.dirname(upload_path), exist_ok=True)
        photo.save(upload_path)

    db = get_db_connection()
    cursor = db.cursor()
    sql = """
    INSERT INTO mentors(name,email,skills,experience_years,bio,rating,price_per_session,profile_photo)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """
    cursor.execute(sql,(name,email,skills,experience,bio,rating,price,filename))
    db.commit()
    cursor.close()
    db.close()

    return redirect('/mentors_list')

# =========================
# Show All Mentors
# =========================
@app.route('/mentors_list')
def mentors_list():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT name, skills, experience_years, bio, rating, price_per_session, profile_photo FROM mentors")
    mentors = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template('mentors_list.html', mentors=mentors)

# =========================
# Logout
# =========================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/save_progress', methods=['POST'])
def save_progress():
    if 'user_id' not in session:
        return jsonify({"status":"error","message":"login required"}), 401

    if request.is_json:
        data = request.get_json()
        course = data.get('course')
        module = int(data.get('module'))
        score = int(data.get('score'))
    else:
        course = request.form.get('course')
        module = int(request.form.get('module'))
        score = int(request.form.get('score'))

    db = get_db_connection()
    cursor = db.cursor()
    sql = """
    INSERT INTO course_progress (user_id, course_name, module_completed, quiz_score)
    VALUES (%s,%s,%s,%s)
    ON DUPLICATE KEY UPDATE
    module_completed=VALUES(module_completed),
    quiz_score=VALUES(quiz_score)
    """
    cursor.execute(sql, (session['user_id'], course, module, score))
    db.commit()
    cursor.close()
    db.close()
    
    return jsonify({"status":"success","course":course,"module":module,"score":score})

# =========================
# Payment Page
# =========================
@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if 'user_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        amount = request.form.get('amount')

        db = get_db_connection()
        cursor = db.cursor()

        # Save payment
        cursor.execute("""
            INSERT INTO payments (user_id, amount, status)
            VALUES (%s, %s, %s)
        """, (session['user_id'], amount, "SUCCESS"))

        # Make user premium
        cursor.execute("""
            UPDATE users SET is_premium=TRUE WHERE user_id=%s
        """, (session['user_id'],))

        db.commit()
        cursor.close()
        db.close()

        return redirect('/courses')

    return render_template('payment.html')




# =========================
# Run App
# =========================
if __name__ == '__main__':
    app.run(debug=True)

    