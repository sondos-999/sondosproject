from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "أهلاً بك في واجهة Flask داخل Docker 💻✨",
        "routes": ["/", "/about", "/status"]
    })

@app.route('/about')
def about():
    return jsonify({
        "project": "Flask + Docker",
        "author": "سنوسة الحلوة ❤️"
    })

@app.route('/status')
def status():
    return jsonify({
        "status": "شغال تمام 👌",
        "docker": True
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
