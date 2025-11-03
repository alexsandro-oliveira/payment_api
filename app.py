import os
from flask import Flask, jsonify
from repository.database import db
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

@app.route('/payments/pix', methods=['POST'])
def create_pix_payment():
    return jsonify({"message": "Pix payment created"})

@app.route('/payments/pix/confirmation', methods=['POST'])
def confirm_pix_payment():
    return jsonify({"message": "Pix payment confirmed"})

@app.route('/payments/pix/<int:payment_id>', methods=['GET'])
def payment_pix_page(payment_id):
    return ('Pagamento Pix')

if __name__ == '__main__':
    app.run(debug=True)