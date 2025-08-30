# shared/crypto_utils.py
import nacl.utils
from nacl.public import PrivateKey, PublicKey, Box
from nacl.secret import SecretBox
from nacl.encoding import Base64Encoder
import hashlib

def generate_keypair():
    """Генерирует ECC-ключ (Curve25519)"""
    sk = PrivateKey.generate()
    pk = sk.public_key
    return sk.encode(encoder=Base64Encoder), pk.encode(encoder=Base64Encoder)

def encrypt_message(message: str, recipient_pk: str, sender_sk: str) -> dict:
    """Шифрует сообщение (AES + Curve25519)"""
    recipient_pk = PublicKey(recipient_pk, encoder=Base64Encoder)
    sender_sk = PrivateKey(sender_sk, encoder=Base64Encoder)
    box = Box(sender_sk, recipient_pk)
    nonce = nacl.utils.random(Box.NONCE_SIZE)
    encrypted = box.encrypt(message.encode(), nonce)
    return {
        "ciphertext": encrypted.ciphertext.hex(),
        "nonce": encrypted.nonce.hex(),
        "version": "v1"
    }

def decrypt_message(encrypted_ dict, sender_pk: str, recipient_sk: str) -> str:
    """Расшифровывает сообщение"""
    sender_pk = PublicKey(sender_pk, encoder=Base64Encoder)
    recipient_sk = PrivateKey(recipient_sk, encoder=Base64Encoder)
    box = Box(recipient_sk, sender_pk)
    ciphertext = bytes.fromhex(encrypted_data["ciphertext"])
    nonce = bytes.fromhex(encrypted_data["nonce"])
    decrypted = box.decrypt(ciphertext, nonce)
    return decrypted.decode()