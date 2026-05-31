from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Docker Application Architecture</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f7f6; margin: 0; padding: 0; display: flex; justify-content: center; align-items: center; height: 100vh; color: #333; }
            .container { background-color: #ffffff; padding: 40px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); max-width: 600px; text-align: center; border-top: 5px solid #0056b3; }
            h1 { color: #0056b3; margin-bottom: 10px; }
            p { font-size: 1.1em; line-height: 1.6; color: #555; }
            .status-badge { display: inline-block; background-color: #28a745; color: white; padding: 5px 15px; border-radius: 20px; font-weight: bold; margin-top: 20px; }
            .footer { margin-top: 30px; font-size: 0.9em; color: #777; border-top: 1px solid #eee; padding-top: 15px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Application Container Running</h1>
            <p>Welcome to the Level 3 Docker Implementation. This web service is currently executing inside an isolated containerized environment.</p>
            <div class="status-badge">Service Operational</div>
            <div class="footer">
                Developed by: Benish Zahra | Roll No: BSIT51S24R064
            </div>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return {"status": "Operational", "service": "Web Interface", "code": 200}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)