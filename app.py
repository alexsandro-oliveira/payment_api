import os
from flask import Flask, jsonify, request, send_file, render_template
from repository.database import db
from dotenv import load_dotenv
from db_models.payment import Payment
from datetime import datetime, timedelta
from payments.pix import Pix

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

@app.route('/payments/pix', methods=['POST'])
def create_pix_payment():
    data = request.get_json()
    if 'value' not in data:
        return jsonify({"error": "Value is required"}), 400
    expiration_date = datetime.now() + timedelta(minutes=30)
    new_payment = Payment(value=data['value'], expiration_date=expiration_date)
    
    pix_obj = Pix()
    data_payment_pix = pix_obj.create_payment()
    new_payment.bank_payment_id = data_payment_pix['bank_payment_id']
    new_payment.qr_code = data_payment_pix['qr_code_path']
    
    db.session.add(new_payment)
    db.session.commit()
    return jsonify({"message": "Pix payment created", "payment": new_payment.to_dict()})

#rota para acessar a imagem do qrcode
@app.route('/payments/pix/qr_code/<file_name>', methods=['GET'])
def get_image(file_name):
    return send_file(f'static/img/{file_name}.png', mimetype='image/png')

@app.route('/payments/pix/confirmation', methods=['POST'])
def confirm_pix_payment():
    return jsonify({"message": "Pix payment confirmed"})

# Pagina para mostrar o pagamento por Pix
@app.route('/payments/pix/<int:payment_id>', methods=['GET'])
def payment_pix_page(payment_id):
    payment = Payment.query.get(payment_id)
    if not payment:
        return render_template('404.html')
        
    return render_template('payment.html', 
                            payment_id=payment.id, 
                            value=payment.value, 
                            host='http://127.0.0.1:5000', 
                            qr_code=payment.qr_code)


if __name__ == '__main__':
    app.run(debug=True)