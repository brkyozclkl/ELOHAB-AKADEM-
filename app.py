from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'elohab2024secretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///elohab.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Veritabanı modelleri
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    grade = db.Column(db.Integer, nullable=False)  # 1-4 sınıf
    semester = db.Column(db.String(20), nullable=False)  # Güz/Bahar
    description = db.Column(db.Text)
    credits = db.Column(db.Integer, default=3)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref=db.backref('notes', lazy=True))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    file_path = db.Column(db.String(200))

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_text = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    course = db.relationship('Course', backref=db.backref('questions', lazy=True))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    grade = db.Column(db.Integer, nullable=False)
    file_path = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Mentorship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mentor_name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    contact = db.Column(db.String(100), nullable=False)
    image_url = db.Column(db.String(200))

# Ana sayfa
@app.route('/')
def index():
    return render_template('index.html')

# Hakkımızda sayfası
@app.route('/about')
def about():
    return render_template('about.html')

# Üye olma sayfası
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']
        
        if password != confirm_password:
            flash('Şifreler eşleşmiyor!', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Bu kullanıcı adı zaten kullanılıyor!', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Bu email adresi zaten kullanılıyor!', 'error')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Başarıyla üye oldunuz! Şimdi giriş yapabilirsiniz.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

# Giriş sayfası
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['is_admin'] = user.is_admin
            
            user.last_login = datetime.utcnow()
            db.session.commit()
            
            flash('Başarıyla giriş yapıldı!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Hatalı kullanıcı adı veya şifre!', 'error')
    
    return render_template('login.html')

# Çıkış
@app.route('/logout')
def logout():
    session.clear()
    flash('Çıkış yapıldı!', 'success')
    return redirect(url_for('index'))

# Sınıf seçimi sayfası
@app.route('/grade/<int:grade>')
def grade_page(grade):
    courses = Course.query.filter_by(grade=grade).order_by(Course.semester, Course.name).all()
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
            session['user_id'] = user.id
            session['username'] = user.username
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
    
    users = User.query.all()
    courses = Course.query.all()
    notes = Note.query.all()
    questions = Question.query.all()
    projects = Project.query.all()
    mentors = Mentorship.query.all()
    
    return render_template('admin_dashboard.html', 
                         users=users, courses=courses, notes=notes, 
                         questions=questions, projects=projects, mentors=mentors)

# Admin çıkış
@app.route('/admin/logout')
def admin_logout():
    session.clear()
    flash('Çıkış yapıldı!', 'success')
    return redirect(url_for('index'))

# Admin - Kullanıcı silme
@app.route('/admin/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    
    user = User.query.get_or_404(user_id)
    if user.is_admin:
        flash('Admin kullanıcısı silinemez!', 'error')
    else:
        db.session.delete(user)
        db.session.commit()
        flash('Kullanıcı başarıyla silindi!', 'success')
    
    return redirect(url_for('admin_dashboard'))

# Admin - Ders ekleme
@app.route('/admin/add_course', methods=['POST'])
def add_course():
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    
    name = request.form['name']
    grade = int(request.form['grade'])
    semester = request.form['semester']
    description = request.form['description']
    
    course = Course(name=name, grade=grade, semester=semester, description=description)
    db.session.add(course)
    db.session.commit()
    
    flash('Ders başarıyla eklendi!', 'success')
    return redirect(url_for('admin_dashboard'))

# Admin - Ders silme
@app.route('/admin/delete_course/<int:course_id>', methods=['POST'])
def delete_course(course_id):
    if not session.get('admin'):
        return redirect(url_for('admin_login'))
    
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    
    flash('Ders başarıyla silindi!', 'success')
    return redirect(url_for('admin_dashboard'))

# Veritabanını oluştur ve örnek veriler ekle
def create_tables():
    # Mevcut veritabanını sıfırla (yeni şema için)
    db.drop_all()
    db.create_all()
    
    # Admin kullanıcısı oluştur
    if not User.query.filter_by(username='admin').first():
        admin_user = User(
            username='admin',
            email='admin@elohab.edu.tr',
            password_hash=generate_password_hash('admin123'),
            is_admin=True
        )
        db.session.add(admin_user)
        
        # Dersler.txt'den dersleri ekle
        courses = [
            # 1. Sınıf - Güz
            Course(name='Matematik I', grade=1, semester='Güz', description='Birinci sınıf matematik dersi', credits=4),
            Course(name='Fizik I', grade=1, semester='Güz', description='Birinci sınıf fizik dersi', credits=4),
            Course(name='Elektronik ve Haberleşme Mühendisliğine Giriş', grade=1, semester='Güz', description='Bölüm tanıtım dersi', credits=2),
            Course(name='Lineer Cebir', grade=1, semester='Güz', description='Lineer Cebir dersi', credits=3),
            
            # 1. Sınıf - Bahar
            Course(name='Matematik II', grade=1, semester='Bahar', description='İkinci yarıyıl matematik dersi', credits=4),
            Course(name='Fizik II', grade=1, semester='Bahar', description='İkinci yarıyıl fizik dersi', credits=4),
            Course(name='Bilgisayar Programlama', grade=1, semester='Bahar', description='Bilgisayar programlama temelleri', credits=3),
            Course(name='Ölçme ve Laboratuvar', grade=1, semester='Bahar', description='Ölçme ve laboratuvar teknikleri', credits=2),
            Course(name='Elektrik Devre Temelleri', grade=1, semester='Bahar', description='Elektrik devre temelleri', credits=3),
            
            # 2. Sınıf - Güz
            Course(name='Elektronik-1', grade=2, semester='Güz', description='Elektronik temelleri', credits=4),
            Course(name='Olasılık ve Rastlantısal Değişken', grade=2, semester='Güz', description='Olasılık teorisi', credits=3),
            Course(name='Devre Analizi', grade=2, semester='Güz', description='Elektrik devre analizi', credits=4),
            Course(name='Sayısal Tasarım', grade=2, semester='Güz', description='Sayısal devre tasarımı', credits=3),
            Course(name='Elektronik-1 Lab', grade=2, semester='Güz', description='Elektronik laboratuvar uygulamaları', credits=2),
            
            # 2. Sınıf - Bahar
            Course(name='Elektronik-2', grade=2, semester='Bahar', description='İleri elektronik devreler', credits=4),
            Course(name='İşaret ve Sistemler', grade=2, semester='Bahar', description='İşaret ve sistem analizi', credits=4),
            Course(name='Mikroişlemciler', grade=2, semester='Bahar', description='Mikroişlemci mimarisi', credits=3),
            Course(name='Elektronik Laboratuvar 2', grade=2, semester='Bahar', description='İleri elektronik laboratuvar', credits=2),
            Course(name='Elektromanyetik Alan Teorisi', grade=2, semester='Bahar', description='Elektromanyetik alan teorisi', credits=4),
            
            # 3. Sınıf - Güz
            Course(name='Elektronik Laboratuvar II', grade=3, semester='Güz', description='Elektronik laboratuvar uygulamaları', credits=2),
            Course(name='Analog Haberleşme', grade=3, semester='Güz', description='Analog haberleşme sistemleri', credits=4),
            Course(name='Sayısal İşaret İşleme', grade=3, semester='Güz', description='Dijital işaret işleme', credits=4),
            Course(name='E. Manyetik Dalga Teorisi', grade=3, semester='Güz', description='Elektromanyetik dalga teorisi', credits=4),
            Course(name='Mesleki Yabancı Dil II', grade=3, semester='Güz', description='İleri mesleki İngilizce', credits=2),
            
            # 3. Sınıf - Bahar
            Course(name='Kontrol Sistemleri', grade=3, semester='Bahar', description='Otomatik kontrol sistemleri', credits=3),
            Course(name='Seçmeli Ders I', grade=3, semester='Bahar', description='Seçimlik ders', credits=3),
            Course(name='Seçmeli Ders II', grade=3, semester='Bahar', description='Seçimlik ders', credits=3),
            
            # 4. Sınıf - Güz
            Course(name='MÜHTAS-1', grade=4, semester='Güz', description='Birinci mühendislik projesi', credits=3),
            Course(name='MÜHTAS-2', grade=4, semester='Güz', description='İkinci mühendislik projesi', credits=3),
            Course(name='MÜHTAS-3', grade=4, semester='Güz', description='Üçüncü mühendislik projesi', credits=3),
            Course(name='Bitirme Projesi', grade=4, semester='Güz', description='Bitirme projesi', credits=4),
            Course(name='Seçmeli Ders III', grade=4, semester='Güz', description='Seçimlik ders', credits=3),
            Course(name='Seçmeli Ders IV', grade=4, semester='Güz', description='Seçimlik ders', credits=3),
            
            # 4. Sınıf - Bahar
            Course(name='Görüntü İşleme', grade=4, semester='Bahar', description='Dijital görüntü işleme teknikleri', credits=3),
            Course(name='Seçmeli Ders V', grade=4, semester='Bahar', description='Seçimlik ders', credits=3),
            Course(name='Seçmeli Ders VI', grade=4, semester='Bahar', description='Seçimlik ders', credits=3)
        ]
        
        for course in courses:
            db.session.add(course)
        
        # Örnek notlar
        notes = [
            Note(title='Matematik I - Türev', content='Türev konusu detaylı açıklama...', course_id=4),
            Note(title='Fizik I - Mekanik', content='Mekanik konusu detaylı açıklama...', course_id=5)
        ]
        
        for note in notes:
            db.session.add(note)
        
        # Örnek sorular
        questions = [
            Question(question_text='Türev nedir?', answer='Bir fonksiyonun değişim oranıdır.', year=2023, course_id=4),
            Question(question_text='Newton\'un 1. yasası nedir?', answer='Eylemsizlik yasasıdır.', year=2023, course_id=5)
        ]
        
        for question in questions:
            db.session.add(question)
        
        # Örnek projeler
        projects = [
            Project(title='LED Kontrol Sistemi', description='Arduino ile LED kontrol projesi', grade=1),
            Project(title='Sensör Uygulaması', description='Çeşitli sensörlerle veri toplama', grade=2),
            Project(title='Haberleşme Protokolü', description='Kablosuz haberleşme protokolü geliştirme', grade=3),
            Project(title='MÜHTAS-1 Projesi', description='Birinci mühendislik projesi - Rasgele proje konuları', grade=4),
            Project(title='MÜHTAS-2 Projesi', description='İkinci mühendislik projesi - Rasgele proje konuları', grade=4),
            Project(title='MÜHTAS-3 Projesi', description='Üçüncü mühendislik projesi - Rasgele proje konuları', grade=4),
            Project(title='Bitirme Projesi', description='Bitirme projesi - Görüntü işleme projeleri', grade=4)
        ]
        
        for project in projects:
            db.session.add(project)
        
        # İstediğiniz mentorlar
        mentors = [
            Mentorship(
                mentor_name='Bedirhan Durmuş', 
                subject='Elektronik ve Haberleşme', 
                description='Elektronik devre tasarımı ve haberleşme sistemleri konularında mentorluk yapmaktayım. Öğrencilerin proje geliştirme ve teknik becerilerini geliştirmelerine yardımcı oluyorum.', 
                contact='bedirhan.durmus@elohab.edu.tr',
                image_url='https://via.placeholder.com/150/28a745/ffffff?text=BD'
            ),
            Mentorship(
                mentor_name='Ömer Güzeller', 
                subject='Matematik ve Fizik', 
                description='Matematik ve fizik temelleri konularında mentorluk yapmaktayım. Öğrencilerin analitik düşünme becerilerini geliştirmelerine ve zorlu konuları anlamalarına yardımcı oluyorum.', 
                contact='omer.guzeller@elohab.edu.tr',
                image_url='https://via.placeholder.com/150/20c997/ffffff?text=OG'
            ),
            Mentorship(
                mentor_name='Berkay Özçelikel', 
                subject='Bilgisayar ve Programlama', 
                description='Bilgisayar programlama, algoritma tasarımı ve yazılım geliştirme konularında mentorluk yapmaktayım. Öğrencilerin kodlama becerilerini geliştirmelerine yardımcı oluyorum.', 
                contact='berkay.ozcelikel@elohab.edu.tr',
                image_url='https://via.placeholder.com/150/17a2b8/ffffff?text=BO'
            )
        ]
        
        for mentor in mentors:
            db.session.add(mentor)
        
        db.session.commit()

# Uygulama başlatıldığında veritabanını oluştur
with app.app_context():
    create_tables()

if __name__ == '__main__':
    app.run(debug=True) 