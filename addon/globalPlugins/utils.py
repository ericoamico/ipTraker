import json
import urllib.request

def get_ip_info(ip):
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,org"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
        if data["status"] != "success":
            return {"erro": f"Erro: {data.get('message', 'desconhecido')}"}
        return data
    except Exception as e:
        return {"erro": f"Falha na consulta: {e}"}
