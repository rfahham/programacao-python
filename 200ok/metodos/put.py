# !/usr/bin/env python
# -- coding: utf-8 --

import requests
import urllib3
from colorama import Fore, Style, init
import json  # Importa a biblioteca json

# Inicializa o Colorama
init(autoreset=True)

# Desabilita warnings do urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# URL para requisição PUT
url = "https://serverest.dev/usuarios/"
_id = "LACmbAo739gKnFEg"
url_completa = url + _id

# Dados que você deseja enviar
data = {
  "nome": "Hora do QA - Aprenda tudo sobre QA em: https://www.youtube.com/@horadoqa - Atualizado",
  "email": "horadoqa4@qa.com.br",
  "password": "1q2w3e4r",
  "administrador": "true"
}

# Cabeçalhos que você deseja enviar
headers = {
    'Content-Type': 'application/json',  # Corrigido para usar o formato correto de cabeçalho
    'Accept': '*/*'  # Corrigido para usar o formato correto de cabeçalho
}

try:
    # Converte os dados para JSON antes de enviar
    r = requests.put(url_completa, headers=headers, data=json.dumps(data))  # Faz a requisição PUT

    # Exibindo informações da resposta
    print(Fore.GREEN + f"Status Code: {r.status_code} - {r.reason}" + Style.RESET_ALL)
    
    # Exibindo parte do conteúdo da resposta
    print(r.text[:300])
    
except requests.RequestException as e:
    print(Fore.RED + f"Erro ao acessar {url}: {e}" + Style.RESET_ALL)

