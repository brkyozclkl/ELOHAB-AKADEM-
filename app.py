from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'elohab2024secretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///elohab.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Veritabanı modelleri
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    grade = db.Column(db.Integer, nullable=False)  # 1-4 sınıf
    description = db.Column(db.Text)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref=db.backref('notes', lazy=True))

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_text = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref=db.backref('questions', lazy=True))

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    grade = db.Column(db.Integer, nullable=False)
    file_path = db.Column(db.String(200))

class Mentorship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mentor_name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    contact = db.Column(db.String(100), nullable=False)

# Ana sayfa
@app.route('/')
def index():
    return render_template('index.html')

# Sınıf seçimi sayfası
@app.route('/grade/<int:grade>')
def grade_page(grade):
    courses = Course.query.filter_by(grade=grade).all()
    return render_template('grade.html', grade=grade, courses=courses)

# Ders notları
@app.route('/notes')
def notes():
    courses = Course.query.all()
    selected_course = request.args.get('course_id', type=int)
    if selected_course:
        notes_list = Note.query.filter_by(course_id=selected_course).all()
    else:
        notes_list = Note.query.all()
    return render_template('notes.html', notes=notes_list, courses=courses, selected_course=selected_course)

# Çıkmış sorular
@app.route('/questions')
def questions():
    courses = Course.query.all()
    selected_course = request.args.get('course_id', type=int)
    if selected_course:
        questions_list = Question.query.filter_by(course_id=selected_course).all()
    else:
        questions_list = Question.query.all()
    return render_template('questions.html', questions=questions_list, courses=courses, selected_course=selected_course)

# Projeler
@app.route('/projects')
def projects():
    grade = request.args.get('grade', type=int)
    if grade:
        projects_list = Project.query.filter_by(grade=grade).all()
    else:
        projects_list = Project.query.all()
    return render_template('projects.html', projects=projects_list, selected_grade=grade)

# Mentorluk
@app.route('/mentorship')
def mentorship():
    mentors = Mentorship.query.all()
    return render_template('mentorship.html', mentors=mentors)

# Admin girişi
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        if user and user.is_admin and check_password_hash(user.password_hash, password):
            session['admin'] = True
            flash('Başarıyla giriş yapıldı!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Hatalı kullanıcı adı veya şifre!', 'error')
    
    return render_template('admin_login.html')

# Admin paneli
@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    
    courses = Course.query.all()
    notes = Note.query.all()
    questions = Question.query.all()
    projects = Project.query.all()
    mentors = Mentorship.query.all()
    
    return render_template('admin_dashboard.html', 
                         courses=courses, notes=notes, 
                         questions=questions, projects=projects, mentors=mentors)

# Admin çıkış
@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    flash('Çıkış yapıldı!', 'success')
    return redirect(url_for('index'))

# Veritabanını oluştur ve örnek veriler ekle
def create_tables():
    db.create_all()
    
    # Admin kullanıcısı oluştur
    if not User.query.filter_by(username='admin').first():
        admin_user = User(
            username='admin',
            password_hash=generate_password_hash('admin123'),
            is_admin=True
        )
        db.session.add(admin_user)
        
        # Örnek dersler
        courses = [
            Course(name='Matematik I', grade=1, description='Birinci sınıf matematik dersi'),
            Course(name='Fizik I', grade=1, description='Birinci sınıf fizik dersi'),
            Course(name='Matematik II', grade=2, description='İkinci sınıf matematik dersi'),
            Course(name='Fizik II', grade=2, description='İkinci sınıf fizik dersi'),
            Course(name='Elektronik', grade=3, description='Üçüncü sınıf elektronik dersi'),
            Course(name='Sistem Analizi', grade=4, description='Dördüncü sınıf sistem analizi dersi')
        ]
        
        for course in courses:
            db.session.add(course)
        
        # Örnek notlar
        notes = [
            Note(title='Matematik I - Türev', content='Türev konusu detaylı açıklama...', course_id=1),
            Note(title='Fizik I - Mekanik', content='Mekanik konusu detaylı açıklama...', course_id=2)
        ]
        
        for note in notes:
            db.session.add(note)
        
        # Örnek sorular
        questions = [
            Question(question_text='Türev nedir?', answer='Bir fonksiyonun değişim oranıdır.', year=2023, course_id=1),
            Question(question_text='Newton\'un 1. yasası nedir?', answer='Eylemsizlik yasasıdır.', year=2023, course_id=2)
        ]
        
        for question in questions:
            db.session.add(question)
        
        # Örnek projeler
        projects = [
            Project(title='LED Kontrol Sistemi', description='Arduino ile LED kontrol projesi', grade=1),
            Project(title='Sensör Uygulaması', description='Çeşitli sensörlerle veri toplama', grade=2)
        ]
        
        for project in projects:
            db.session.add(project)
        
        # Örnek mentorlar
        mentors = [
            Mentorship(mentor_name='Dr. Ahmet Yılmaz', subject='Matematik', description='Matematik alanında mentorluk', contact='ahmet@elohab.edu.tr'),
            Mentorship(mentor_name='Dr. Fatma Demir', subject='Fizik', description='Fizik alanında mentorluk', contact='fatma@elohab.edu.tr')
        ]
        
        for mentor in mentors:
            db.session.add(mentor)
        
        db.session.commit()

# Uygulama başlatıldığında veritabanını oluştur
with app.app_context():
    create_tables()

if __name__ == '__main__':
    app.run(debug=True) 