import requests

def call_webhook(
    url: str,
    method: str = "POST",
    data: dict = None,
    headers: dict = None
):
    """
    Sends a request to the specified URL using the given method.

    Args:
        url (str): The webhook or API URL.
        method (str): HTTP method ('GET', 'POST', 'PUT', 'DELETE').
        data (dict): JSON data to send (for POST/PUT).
        headers (dict): Optional headers to send.
    """
    try:
        method = method.upper()
        if method == "GET":
            response = requests.get(url, params=data, headers=headers)
        elif method == "POST":
            response = requests.post(url, json=data, headers=headers)
        elif method == "PUT":
            response = requests.put(url, json=data, headers=headers)
        elif method == "DELETE":
            response = requests.delete(url, json=data, headers=headers)
        else:
            raise ValueError(f"Unsupported method: {method}")

        response.raise_for_status()
        print(f"✅ Success: {response.status_code}")
        print(f"Response: {response.text}")
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"❌ Error calling webhook: {e}")
        return None
