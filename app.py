import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from model_utils import XRayAnalyzer
from utils.preprocessing import apply_clahe

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['OUTPUT_FOLDER'] = os.path.join('static', 'results')

os.makedirs(os.path.join(app.root_path, app.config['UPLOAD_FOLDER']), exist_ok=True)
os.makedirs(os.path.join(app.root_path, app.config['OUTPUT_FOLDER']), exist_ok=True)

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# --- Database Model ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

# --- Model Initialization ---
# Initialize lazily or globally
analyzer = None

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Routes ---

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/evaluation')
def evaluation():
    return render_template('evaluation.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('detect'))
        else:
            flash('Invalid username or password', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register'))
            
        new_user = User(username=username, password=generate_password_hash(password))
        db.session.add(new_user)
        db.session.commit()
        login_user(new_user)
        return redirect(url_for('detect'))
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/detect', methods=['GET', 'POST'])
@login_required
def detect():
    global analyzer
    if analyzer is None:
         # Fallback if before_first_request didn't run
         analyzer = XRayAnalyzer()

    if request.method == 'POST':
        if 'image' not in request.files:
            flash('No file part', 'error')
            return redirect(request.url)
        
        file = request.files['image']
        if file.filename == '':
            flash('No selected file', 'error')
            return redirect(request.url)
            
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.root_path, app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Process Image
            output_dir = os.path.join(app.root_path, app.config['OUTPUT_FOLDER'])
            
            # Module 1: Preprocessing (CLAHE)
            clahe_filename = 'clahe_' + filename
            clahe_path = os.path.join(output_dir, clahe_filename)
            apply_clahe(filepath, clahe_path)

            results = analyzer.process_image(filepath, output_dir)
            results['clahe_image'] = clahe_filename
            
            return render_template('detect.html', results=results)
            
    return render_template('detect.html', results=None)

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, make_response
import datetime

# ... (existing imports)

# ... (existing routes)

from fpdf import FPDF
import datetime

# ... (existing imports)

class PDFReport(FPDF):
    def header(self):
        # Premium Blue Header
        self.set_fill_color(0, 50, 100) # Dark Blue
        self.rect(0, 0, 210, 40, 'F')
        
        # Title of Project
        self.set_font('Arial', 'B', 20)
        self.set_text_color(255, 255, 255)
        self.cell(0, 20, 'Chest X-Ray Diagnostics', 0, 1, 'C')
        
        # Subtitle
        self.set_font('Arial', 'I', 12)
        self.cell(0, 10, 'AI-Powered Analysis Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, 'Generated by ChestX-Ray AI | Page ' + str(self.page_no()), 0, 0, 'C')

@app.route('/download_report/<filename>')
@login_required
def download_report(filename):
    # Filename passed here MUST be the source filename (e.g. '0001.png')
    # If it is the processed filename, we try to strip prefix, but let's assume source for now.
    
    filepath = os.path.join(app.root_path, app.config['UPLOAD_FOLDER'], filename)
    output_dir = os.path.join(app.root_path, app.config['OUTPUT_FOLDER'])
    
    # Check if file exists, if not, it might be a mismatch from template.
    if not os.path.exists(filepath):
        # Try to find it in output or fallback? 
        # Actually, let's just proceed. The user likely clicked on the button generated with results.source_filename
        # But if the button was generated with older logic (results.original_image), it might be '001_orig.png'.
        # Let's fix that in template later. For now, assume correct filename.
         if not os.path.exists(filepath):
             # Try stripping _orig if present
             if '_orig' in filename:
                 clean_name = filename.replace('_orig', '')
                 filepath = os.path.join(app.root_path, app.config['UPLOAD_FOLDER'], clean_name)
                 filename = clean_name
    
    if not os.path.exists(filepath):
        flash('Report generation failed: File not found.', 'error')
        return redirect(url_for('detect'))

    # Re-run inference to get details
    global analyzer
    if analyzer is None:
        analyzer = XRayAnalyzer()
    
    # Process
    results = analyzer.process_image(filepath, app.config['OUTPUT_FOLDER'])
    
    # Create PDF
    pdf = PDFReport()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Patient Info Block
    pdf.set_font('Arial', 'B', 12)
    pdf.set_text_color(0, 50, 100)
    pdf.cell(0, 10, 'Patient / Examination Details:', 0, 1, 'L')
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(0)
    pdf.cell(40, 8, f'Patient Name/ID: {current_user.username}', 0, 0)
    pdf.cell(0, 8, f'Date: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}', 0, 1, 'R')
    pdf.cell(0, 8, f'File Reference: {filename}', 0, 1, 'L')
    pdf.ln(5)
    
    # Images Grid (2x2)
    # 1. Original
    # 2. Preprocessing (CLAHE) - Need path. 
    # NOTE: app.py logic logic for module 1 was just running apply_clahe but not returning path in process_image results usually.
    # We added 'clahe_' logic in detect route manually. We need to reproduce it here.
    
    clahe_filename = 'clahe_' + filename
    clahe_path = os.path.join(output_dir, clahe_filename)
    # Ensure generated if missing
    from utils.preprocessing import apply_clahe
    if not os.path.exists(clahe_path):
        apply_clahe(filepath, clahe_path)
        
    # Get other paths from results
    orig_img_path = os.path.join(output_dir, results['original_image'])
    seg_img_path = os.path.join(output_dir, results['segmentation_image'])
    heatmap_img_path = os.path.join(output_dir, results['heatmap_image'])
    
    # Images Row 1
    pdf.set_font('Arial', 'B', 10)
    y_start = pdf.get_y()
    
    # Image 1: Original
    pdf.cell(90, 8, '1. Original Image', 0, 0, 'C')
    pdf.cell(90, 8, '2. Preprocessing (CLAHE)', 0, 1, 'C')
    
    img_y = pdf.get_y()
    try:
        pdf.image(orig_img_path, x=15, y=img_y, w=80)
        pdf.image(clahe_path, x=105, y=img_y, w=80)
    except Exception as e:
        print(f"Image load error: {e}")
        
    pdf.ln(85) # Space for images
    
    # Image Row 2
    pdf.cell(90, 8, '3. Segmentation Analysis', 0, 0, 'C')
    pdf.cell(90, 8, '4. Heatmap Detection', 0, 1, 'C')
    
    img_y = pdf.get_y()
    try:
        pdf.image(seg_img_path, x=15, y=img_y, w=80)
        pdf.image(heatmap_img_path, x=105, y=img_y, w=80)
    except Exception as e:
        print(f"Image load error: {e}")

    pdf.ln(90)
    
    # Findings Table
    pdf.set_fill_color(240, 240, 240)
    pdf.set_font('Arial', 'B', 12)
    pdf.set_text_color(0, 50, 100)
    pdf.cell(0, 10, 'AI Diagnostic Findings', 0, 1, 'L', fill=True)
    pdf.ln(2)
    
    pdf.set_font('Arial', 'B', 10)
    pdf.set_fill_color(200, 220, 255)
    pdf.set_text_color(0)
    # Header
    pdf.cell(100, 10, 'Pathology', 1, 0, 'L', fill=True)
    pdf.cell(40, 10, 'Confidence', 1, 0, 'C', fill=True)
    pdf.cell(50, 10, 'Status', 1, 1, 'C', fill=True)
    
    # Rows
    pdf.set_font('Arial', '', 10)
    for label, score in results['predictions']:
        pdf.cell(100, 10, label, 1)
        pdf.cell(40, 10, f"{score*100:.2f}%", 1, 0, 'C')
        
        status = 'Positive' if score > 0.5 else 'Negative'
        # Highlight positives
        if score > 0.5:
            pdf.set_text_color(200, 0, 0)
            pdf.set_font('Arial', 'B', 10)
        else:
            pdf.set_text_color(0)
            pdf.set_font('Arial', '', 10)
            
        pdf.cell(50, 10, status, 1, 1, 'C')
        pdf.set_text_color(0) # Reset
        pdf.set_font('Arial', '', 10)

    # Disclaimer
    pdf.set_y(-30)
    pdf.set_font('Arial', 'I', 8)
    pdf.multi_cell(0, 5, "Disclaimer: This report is generated by an Artificial Intelligence system. It is intended for assistance purposes only and does not constitute a final medical diagnosis. All findings must be reviewed and verified by a certified radiologist.")

    # Output
    response = make_response(pdf.output(dest='S').encode('latin1')) # encode for robust streaming
    response.headers["Content-Disposition"] = f"attachment; filename=Report_{filename.split('.')[0]}.pdf"
    response.headers["Content-Type"] = "application/pdf"
    return response

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
