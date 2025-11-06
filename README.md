# 💳 Payment API - Sistema de Pagamentos com PIX

<div align="center">

![Flask](https://img.shields.io/badge/Flask-2.3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SocketIO](https://img.shields.io/badge/Socket.IO-010101?style=for-the-badge&logo=socket.io&logoColor=white)

Uma API completa para processamento de pagamentos via PIX com geração de QR Code e confirmação em tempo real usando WebSockets.

[Sobre](#-sobre) •
[Funcionalidades](#-funcionalidades) •
[Tecnologias](#-tecnologias) •
[Instalação](#-instalação) •
[Uso](#-uso) •
[API](#-documentação-da-api) •
[Testes](#-testes)

</div>

---

## 📋 Sobre

Este projeto é uma API REST desenvolvida em Flask para gerenciamento de pagamentos via PIX. A aplicação permite criar pagamentos, gerar QR Codes automaticamente e confirmar transações em tempo real através de WebSockets, proporcionando uma experiência fluida e moderna para sistemas de pagamento.

### ✨ Destaques

- 🔄 **Atualizações em Tempo Real**: Utiliza WebSockets para notificar confirmações de pagamento instantaneamente
- 📱 **QR Code Dinâmico**: Geração automática de QR Codes para cada transação
- ⏱️ **Expiração Automática**: Pagamentos expiram após 30 minutos
- 🗄️ **Persistência de Dados**: Armazenamento em banco de dados SQLite
- 🎨 **Interface Web**: Templates HTML para visualização de pagamentos
- 🐳 **Docker Ready**: Configuração Docker Compose para MySQL (preparado para expansão)

---

## 🚀 Funcionalidades

- ✅ Criar novos pagamentos PIX com valor especificado
- ✅ Gerar QR Codes automaticamente para cada pagamento
- ✅ Consultar detalhes de pagamentos
- ✅ Confirmar pagamentos recebidos
- ✅ Notificações em tempo real via WebSockets
- ✅ Interface web para visualização de pagamentos
- ✅ Páginas de confirmação e erro personalizadas
- ✅ Validação de dados e tratamento de erros

---

## 🛠️ Tecnologias

Este projeto foi desenvolvido com as seguintes tecnologias:

### Backend
- **[Flask 2.3.0](https://flask.palletsprojects.com/)** - Framework web minimalista e poderoso
- **[Flask-SQLAlchemy 3.1.1](https://flask-sqlalchemy.palletsprojects.com/)** - ORM para banco de dados
- **[Flask-SocketIO 5.3.6](https://flask-socketio.readthedocs.io/)** - WebSockets para comunicação em tempo real

### Bibliotecas
- **[qrcode 7.4.2](https://github.com/lincolnloop/python-qrcode)** - Geração de QR Codes
- **[Pillow 10.2.0](https://pillow.readthedocs.io/)** - Processamento de imagens
- **[python-dotenv 1.2.1](https://github.com/theskumar/python-dotenv)** - Gerenciamento de variáveis de ambiente

### Banco de Dados
- **SQLite** - Banco de dados para desenvolvimento
- **MySQL** - Suporte via Docker Compose (configurável)

### Testes
- **[pytest](https://docs.pytest.org/)** - Framework de testes

---

## 📦 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)
- Git

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/payment-api.git
cd payment-api
```

2. **Crie um ambiente virtual**
```bash
python -m venv venv
```

3. **Ative o ambiente virtual**

No Linux/macOS:
```bash
source venv/bin/activate
```

No Windows:
```bash
venv\Scripts\activate
```

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

5. **Configure as variáveis de ambiente**

Crie um arquivo `.env` na raiz do projeto:
```env
SECRET_KEY=sua-chave-secreta-aqui
```

6. **Inicialize o banco de dados**
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

7. **Execute a aplicação**
```bash
python app.py
```

A API estará disponível em `http://127.0.0.1:5000`

---

## 🐳 Docker (Opcional)

Para usar MySQL com Docker:

```bash
docker-compose up -d
```

> **Nota**: Você precisará ajustar a configuração de `SQLALCHEMY_DATABASE_URI` no `app.py` para usar MySQL ao invés de SQLite.

---

## 💻 Uso

### Criar um Pagamento PIX

```bash
curl -X POST http://127.0.0.1:5000/payments/pix \
  -H "Content-Type: application/json" \
  -d '{"value": 100.50}'
```

### Visualizar Pagamento no Navegador

Acesse: `http://127.0.0.1:5000/payments/pix/<payment_id>`

### Confirmar Pagamento

```bash
curl -X POST http://127.0.0.1:5000/payments/pix/confirmation \
  -H "Content-Type: application/json" \
  -d '{"bank_payment_id": "uuid-do-pagamento", "value": 100.50}'
```

---

## 📚 Documentação da API

### Endpoints

#### `POST /payments/pix`
Cria um novo pagamento PIX.

**Request Body:**
```json
{
  "value": 100.50
}
```

**Response:**
```json
{
  "message": "Pix payment created",
  "payment": {
    "id": 1,
    "value": 100.50,
    "paid": false,
    "bank_payment_id": "uuid-gerado",
    "qr_code": "qr_code_payment_uuid",
    "expiration_date": "2025-11-06T12:30:00",
    "created_at": "2025-11-06T12:00:00"
  }
}
```

---

#### `GET /payments/pix/qr_code/<file_name>`
Retorna a imagem do QR Code.

**Response:** Imagem PNG

---

#### `POST /payments/pix/confirmation`
Confirma um pagamento PIX.

**Request Body:**
```json
{
  "bank_payment_id": "uuid-do-pagamento",
  "value": 100.50
}
```

**Response:**
```json
{
  "message": "The payment has been confirmed"
}
```

---

#### `GET /payments/pix/<payment_id>`
Exibe a página web com detalhes do pagamento.

**Response:** Página HTML renderizada

---

## 🧪 Testes

Execute os testes com pytest:

```bash
# Executar todos os testes
pytest

# Executar com detalhes
pytest -v

# Executar testes específicos
pytest tests/test_pix.py
```

### Estrutura de Testes

```
tests/
└── test_pix.py  # Testes da classe Pix (geração de pagamentos e QR Codes)
```

---

## 📁 Estrutura do Projeto

```
payment-api/
├── app.py                      # Aplicação principal Flask
├── requirements.txt            # Dependências do projeto
├── docker-compose.yml          # Configuração Docker para MySQL
├── .env                        # Variáveis de ambiente (não commitado)
│
├── db_models/                  # Modelos do banco de dados
│   └── payment.py              # Modelo Payment
│
├── payments/                   # Lógica de pagamentos
│   └── pix.py                  # Classe para gerenciar PIX
│
├── repository/                 # Camada de acesso a dados
│   └── database.py             # Configuração do SQLAlchemy
│
├── static/                     # Arquivos estáticos
│   ├── css/
│   │   └── styles.css          # Estilos CSS
│   └── img/                    # QR Codes gerados
│
├── templates/                  # Templates HTML
│   ├── 404.html                # Página de erro 404
│   ├── confirmed_payment.html  # Página de pagamento confirmado
│   └── payment.html            # Página de pagamento pendente
│
└── tests/                      # Testes automatizados
    └── test_pix.py             # Testes da classe Pix
```

---

## 🔒 Segurança

- ⚠️ **Importante**: Nunca commite o arquivo `.env` com suas chaves secretas
- ⚠️ Configure uma `SECRET_KEY` forte em produção
- ⚠️ Em produção, use HTTPS para todas as comunicações
- ⚠️ Implemente autenticação e autorização conforme necessário
- ⚠️ Valide e sanitize todos os dados de entrada

---

## 🔄 WebSockets

A aplicação utiliza Socket.IO para comunicação em tempo real. Quando um pagamento é confirmado, um evento é emitido:

```javascript
// Cliente JavaScript
socket.on('payment-confirmed-{payment_id}', function() {
    // Atualizar interface
    console.log('Pagamento confirmado!');
});
```

---

## 🚧 Possíveis Melhorias Futuras

- [ ] Integração com gateway de pagamento real
- [ ] Autenticação JWT
- [ ] Webhooks para notificações
- [ ] Dashboard administrativo
- [ ] Suporte a múltiplos métodos de pagamento
- [ ] API de relatórios e estatísticas
- [ ] Testes de integração completos
- [ ] Documentação OpenAPI/Swagger
- [ ] Deploy automatizado
- [ ] Monitoramento e logs estruturados

---

## 🤝 Contribuindo

Contribuições são sempre bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 👨‍💻 Autor

Desenvolvido com ❤️ durante o curso da **Rocketseat**

---

<div align="center">

**⭐ Se este projeto foi útil para você, considere dar uma estrela!**

</div>
