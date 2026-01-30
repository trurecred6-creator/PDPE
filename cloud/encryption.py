from cryptography.fernet import Fernet
import base64
import hashlib

# In production, this should be stored securely (env variable, key management system)
# For demo, we'll use a consistent key derived from a passphrase
DEMO_KEY = base64.urlsafe_b64encode(hashlib.sha256(b"PDPE_DEMO_KEY_2024").digest())

def get_cipher():
    """Get Fernet cipher instance"""
    return Fernet(DEMO_KEY)

def encrypt_data(data: str) -> str:
    """Encrypt string data"""
    cipher = get_cipher()
    encrypted = cipher.encrypt(data.encode())
    return base64.urlsafe_b64encode(encrypted).decode()

def decrypt_data(encrypted_data: str) -> str:
    """Decrypt string data"""
    cipher = get_cipher()
    decoded = base64.urlsafe_b64decode(encrypted_data.encode())
    decrypted = cipher.decrypt(decoded)
    return decrypted.decode()

def encrypt_dict(data: dict) -> str:
    """Encrypt dictionary as JSON string"""
    import json
    json_str = json.dumps(data)
    return encrypt_data(json_str)

def decrypt_dict(encrypted_data: str) -> dict:
    """Decrypt to dictionary"""
    import json
    json_str = decrypt_data(encrypted_data)
    return json.loads(json_str)
