from flask import Flask, jsonify


app = Flask(__name__)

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