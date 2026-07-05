#활용

#라이브러리 설치
#설치 방법: terminal powershell에 pip install requests 입력 (현재 폴더 내에 email.py 이름의 파일이 이미 존재하면 안됨)
import requests

#1. 이메일 보내기
def send_email():
    api_url="https://wonieschool.com/api/email"
    payload={
        'to':"tjwlals7805@gmail.com",
        'subject':"안녕하세요!",
        'body':"제가 코딩으로 작성해서 보내는 이메일이에요.",
    }


    api_key = "4291fb9b-2cea-4a96-bfb2-e41fe4a279f8"
    headers={
        'X-Authorization':f"Bearer {api_key}"
    }

    response = requests.post(api_url, json=payload, headers=headers)

    if response.status_code == 200:
        print(response.json())
    else:
        print(response.text) #정상적으로 전송되지 않았다면 그 이유를 프린트



send_email()
