# server/storage.py
import ipfshttpclient

client = ipfshttpclient.connect('/ip4/127.0.0.1/tcp/5001/http')  # Нужен IPFS daemon

def save_to_ipfs( str) -> str:
    res = client.add_str(data)
    return res