import requests

class ProdutoClient:
    def __init__(self):
        # URL base do serviço de produtos
        self.base_url = "http://127.0.0.1:5001/produtos"

    def baixar_estoque(self, produto_id, quantidade):
        """
        Realiza a comunicação síncrona com o serviço de produtos.
        Retorna o objeto response ou None em caso de falha de conexão.
        """
        url = f"{self.base_url}/{produto_id}/reduzir"
        payload = {"quantidade": quantidade}
        
        try:
            response = requests.post(url, json=payload)
            return response
        except requests.exceptions.ConnectionError:
            # Retorna None para indicar que o serviço está offline
            return None