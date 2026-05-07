from flask import Flask, render_template
from calculator import calc_bp
from formulas import physics_library

app = Flask(__name__)
app.register_blueprint(calc_bp)

@app.route('/')
def index():
    return render_template('index.html', library=physics_library)

if __name__ == '__main__':
    app.run(debug=True, port=5000)