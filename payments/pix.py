import uuid
import qrcode

class Pix:
    def __init__(self):
        pass

    def create_payment(self, base_dir=""):
        # criar o pagamento na instituição financeira
        bank_payment_id = str(uuid.uuid4())

        # codigo copia e cola
        hash_payment = f"hash_payment_{bank_payment_id}"

        # gerar o QR code
        img = qrcode.make(hash_payment)

        # salvar o QR code
        qr_code_path = f"{base_dir}static/img/qr_code_payment_{bank_payment_id}.png"
        img.save(qr_code_path)
        
        return {"bank_payment_id": bank_payment_id, "qr_code_path": f'qr_code_payment_{bank_payment_id}'}