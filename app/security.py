from flask import request

def get_client_ip():
    return request.headers.get("X-Forwarded-For", request.remote_addr)
