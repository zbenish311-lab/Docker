from flask import Flask, jsonify
import datetime
import platform

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Production Environment Setup</title>
        <style>
            body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; background-color: #1e1e2f; color: #c8c8d0; margin: 0; padding: 50px; }
            .header { border-bottom: 2px solid #ff4757; padding-bottom: 20px; margin-bottom: 30px; }
            h1 { color: #ffffff; font-weight: 300; }
            .tech-details { background-color: #2b2b3c; padding: 20px; border-radius: 5px; margin-bottom: 30px; border-left: 4px solid #1e90ff; }
            .btn { display: inline-block; background-color: #ff4757; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; font-weight: bold; transition: background 0.3s; }
            .btn:hover { background-color: #ff6b81; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Optimized Production Build</h1>
        </div>
        <div class="tech-details">
            <p><strong>Architecture Strategy:</strong> Multi-Stage Build Implementation</p>
            <p><strong>Objective:</strong> Minimization of final image footprint and security attack surface.</p>
            <p><strong>Developer:</strong> Benish Zahra (BSIT51S24R064)</p>
        </div>
        <a href="/sysinfo" class="btn">Access System Telemetry</a>
    </body>
    </html>
    """

@app.route('/sysinfo')
def sysinfo():
    return jsonify({
        "status": "Operational",
        "server_time_utc": datetime.datetime.utcnow().isoformat(),
        "runtime_environment": platform.python_version(),
        "host_os": platform.system(),
        "architecture": platform.machine(),
        "build_type": "Multi-Stage Docker Image"
    })

@app.route('/health')
def health():
    return jsonify({"status": "Healthy"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)