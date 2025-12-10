import sys
import os

# --- CORREÇÃO DE CAMINHO ---
basedir = os.path.abspath(os.path.dirname(__file__))
sys.path.append(basedir)
# ---------------------------

from flask import Flask
from controllers.pedido_controller import pedido_bp
from database.database import DatabaseSingleton

app = Flask(__name__)

app.register_blueprint(pedido_bp)

if __name__ == '__main__':
    # Inicializa banco
    db = DatabaseSingleton()
    print("Iniciando Serviço de PEDIDOS na porta 5002...")
    # ATENÇÃO: Porta 5002
    app.run(port=5002, debug=True)