from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
import datetime
import os

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////app/data/student_records.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class StudentRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    registration_id = db.Column(db.String(30), unique=True, nullable=False)
    enrollment_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def serialize(self):
        return {
            'record_id': self.id,
            'full_name': self.full_name,
            'registration_id': self.registration_id,
            'enrollment_date': self.enrollment_date.isoformat()
        }

@app.route('/')
def dashboard():
    app_version = os.getenv('APP_VERSION', '1.0.0')
    env_mode = os.getenv('APP_ENV', 'Production')
    
    recent_students = StudentRecord.query.order_by(StudentRecord.id.desc()).limit(5).all()
    table_rows = ""
    for student in recent_students:
        table_rows += f"""
            <tr>
                <td>{student.registration_id}</td>
                <td>{student.full_name}</td>
                <td>{student.enrollment_date.strftime('%Y-%m-%d %H:%M')}</td>
            </tr>
        """
    
    if not table_rows:
        table_rows = "<tr><td colspan='3' style='text-align:center;'>No records found in database.</td></tr>"

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Enterprise Registration System</title>
        <style>
            body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0f172a; color: #e2e8f0; padding: 40px; margin: 0; line-height: 1.6; }}
            .card {{ background: #1e293b; padding: 35px; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); max-width: 850px; margin: 0 auto; border: 1px solid #334155; }}
            h1 {{ border-bottom: 2px solid #334155; padding-bottom: 15px; margin-top: 0; color: #f8fafc; font-weight: 400; letter-spacing: 1px; }}
            h3 {{ color: #94a3b8; font-weight: 500; margin-top: 35px; border-left: 3px solid #38bdf8; padding-left: 10px; }}
            .meta-info {{ display: flex; gap: 15px; margin-bottom: 25px; font-size: 0.85em; color: #cbd5e1; flex-wrap: wrap; }}
            .meta-item {{ background: #334155; padding: 6px 12px; border-radius: 6px; font-weight: 500; letter-spacing: 0.5px; }}
            .accent {{ color: #38bdf8; font-weight: 600; }}
            ul {{ list-style-type: none; padding: 0; display: flex; gap: 15px; margin-top: 15px; }}
            a {{ text-decoration: none; color: #38bdf8; font-weight: 500; padding: 10px 20px; border: 1px solid #38bdf8; border-radius: 6px; display: inline-block; transition: all 0.3s ease; }}
            a:hover {{ background-color: #38bdf8; color: #0f172a; box-shadow: 0 0 12px rgba(56, 189, 248, 0.4); }}
            
            table {{ width: 100%; border-collapse: collapse; margin-top: 15px; background: #0f172a; border-radius: 8px; overflow: hidden; }}
            th, td {{ padding: 14px 15px; text-align: left; border-bottom: 1px solid #334155; }}
            th {{ background-color: #020617; color: #94a3b8; font-weight: 600; text-transform: uppercase; font-size: 0.85em; letter-spacing: 1px; }}
            tr:last-child td {{ border-bottom: none; }}
            tr:hover td {{ background-color: #1e293b; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Enterprise <span class="accent">Registration API</span></h1>
            <div class="meta-info">
                <span class="meta-item">Version: {app_version}</span>
                <span class="meta-item">Environment: {env_mode.capitalize()}</span>
                <span class="meta-item">Developer: Benish Zahra</span>
            </div>
            <p>This system implements a full-stack containerized architecture featuring persistent data volumes, multi-stage builds, and automated health monitoring.</p>
            
            <h3>Recent Database Records</h3>
            <table>
                <thead>
                    <tr>
                        <th>Registration ID</th>
                        <th>Full Name</th>
                        <th>Enrollment Date (UTC)</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows}
                </tbody>
            </table>

            <h3>Available Endpoints</h3>
            <ul>
                <li><a href="/api/v1/students">JSON API: All Records</a></li>
                <li><a href="/healthz">System Diagnostics</a></li>
            </ul>
        </div>
    </body>
    </html>
    """

@app.route('/api/v1/students', methods=['GET'])
def fetch_students():
    records = StudentRecord.query.all()
    return jsonify([record.serialize() for record in records])

@app.route('/api/v1/students', methods=['POST'])
def register_student():
    data = request.json
    if not data or 'full_name' not in data or 'registration_id' not in data:
        return jsonify({"error": "Missing required fields"}), 400
        
    try:
        new_student = StudentRecord(
            full_name=data['full_name'], 
            registration_id=data['registration_id']
        )
        db.session.add(new_student)
        db.session.commit()
        return jsonify(new_student.serialize()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Registration failed. ID may already exist."}), 409

@app.route('/healthz')
def health_check():
    return jsonify({
        "status": "healthy", 
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "database_connected": os.path.exists('/app/data/student_records.db')
    })

if __name__ == '__main__':
    os.makedirs('/app/data', exist_ok=True)
    
    with app.app_context():
        db.create_all()
        
        if not StudentRecord.query.first():
            print("Seeding initial database records...")
            sample_records = [
                StudentRecord(full_name="Benish Zahra", registration_id="CS-2024-001"),
                StudentRecord(full_name="Ali Khan", registration_id="CS-2024-002"),
                StudentRecord(full_name="Sarah Ahmed", registration_id="CS-2024-003")
            ]
            db.session.bulk_save_objects(sample_records)
            db.session.commit()
            print("Database seeded successfully.")
            
    app.run(host='0.0.0.0', port=5000)