# Example workflow implementations
import os
import requests

def send_email(to, subject, body):
    url = os.getenv("GMAIL_SEND_URL")
    if not url:
        print("❌ GMAIL_SEND_URL not set in environment variables.")
        return {"status": "failed", "error": "Missing URL"}

    payload = {
        "to": to,
        "subject": subject,
        "body": body
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print(f"\n📧 Email sent to: {to}")
        return {"status": "sent", "response": response.json()}
    except requests.RequestException as e:
        print(f"\n❌ Failed to send email: {e}")
        return {"status": "failed", "error": str(e)}


# Add more functions as needed
def turn_on_light(location):
    print(f"\n💡 Turning on lights in {location}")
    return {"status": "on"}

def call_corresponding_func(functions):
    if not isinstance(functions, list):
        print("Invalid function list.")
        return

    for item in functions:
        function_name = item.get("function")
        params = item.get("params", {})

        # Safety: Ensure the function exists
        if function_name in globals():
            try:
                func = globals()[function_name]
                result = func(**params)
                print(f"\n✅ Function `{function_name}` executed successfully. Result: {result}")
            except Exception as e:
                print(f"\n❌ Error executing `{function_name}`: {e}")
        else:
            print(f"\n⚠️ Function `{function_name}` not found.")
