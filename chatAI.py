#AI랑 대화하기
import requests
def chat_with_ai():
    api_url="https://wonieschoool.com/api/ai/text_generation"
    api_key = "4291fb9b-2cea-4a96-bfb2-e41fe4a279f9"
    headers={
        'X-Authorization':f"Bearer {api_key}"
    }

    payload={
        "prompt":"안녕, 내 이름은 워니인데 니 이름은 뭐니?"

    }

    response = requests.post(api_url, json=payload, headers=headers)

    if response.status_code == 200:
        print(response.json())
    else:
        print(response.text) #정상적으로 전송되지 않았다면 그 이유를 프린트


chat_with_ai()