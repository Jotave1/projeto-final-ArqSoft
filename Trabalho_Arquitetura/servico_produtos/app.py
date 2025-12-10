from flask import Flask
from controllers.produto_controller import produto_bp

app = Flask(__name__)

# Registra as rotas
app.register_blueprint(produto_bp)

if __name__ == '__main__':
    # Roda na porta 5001 para não conflitar com o outro serviço
    app.run(port=5001, debug=True)