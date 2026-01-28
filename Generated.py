import requests

API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2"
HEADERS = {
    "Authorization": "Bearer YOUR_HUGGINGFACE_API_KEY"
}

def generate_image(prompt):
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json={"inputs": prompt},
        timeout=60
    )

    if response.status_code != 200:
        raise Exception(response.text)

    return response.content