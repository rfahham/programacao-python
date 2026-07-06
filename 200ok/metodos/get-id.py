# !/usr/bin/env python
# -- coding: utf-8 --

import requests
import urllib3
from colorama import Fore, Style, init

# Inicializa o Colorama
init(autoreset=True)

# Desabilita warnings do urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# URL para requisição
url = "https://serverest.dev/usuarios/"
_id = "LACmbAo739gKnFEg"

url_completa = url + _id

# Cabeçalhos que você deseja enviar
headers = {
    'Content-Type': 'application/json',  # Corrigido para usar o formato correto de cabeçalho
    'Accept': '*/*'  # Corrigido para usar o formato correto de cabeçalho
}

try:
    r = requests.get(url_completa, headers=headers, verify=False)  # Ignorando SSL

    # Exibindo informações da resposta
    print(Fore.GREEN + f"Status Code: {r.status_code} - {r.reason}" + Style.RESET_ALL)
    
    # Exibindo parte do conteúdo da resposta
    print(r.text[:500])
    
    # Exibindo os cabeçalhos da resposta
    print("-----------------------")
    print("Cabeçalhos da Resposta:")
    print("-----------------------")
    for key, value in r.headers.items():
        print(f"{key}: {value}")

except requests.RequestException as e:
    print(Fore.RED + f"Erro ao acessar {url}: {e}" + Style.RESET_ALL)

# curl -X 'GET' 'https://serverest.dev/usuarios/LACmbAo739gKnFEg' -H 'accept: */*'