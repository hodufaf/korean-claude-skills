# 전후 비교: public-data-api

> 이 스킬의 공통 함정 표를 적용해 고친 예시입니다. `BASE`는 쓰려는 API 상세 페이지에 적힌 요청 주소로 바꿔 쓰세요.

**상황:** `SERVICE_KEY_IS_NOT_REGISTERED_ERROR`가 계속 나고, 가끔 결과가 1건이면 코드가 멈춘다.

## 전

```python
import requests

ENCODING_KEY = "여기에_키를_직접_붙여넣음"
url = f"{BASE}?serviceKey={ENCODING_KEY}"
r = requests.get(url, params={"pageNo": 1, "numOfRows": 100})
items = r.json()["response"]["body"]["items"]["item"]
for it in items:
    print(it)
```

## 후

```python
import os, requests

KEY = os.environ["DATA_GO_KR_KEY"]  # Decoding 키를 환경변수로

def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]

r = requests.get(BASE, params={"serviceKey": KEY, "pageNo": 1, "numOfRows": 1, "_type": "json"}, timeout=15)
r.raise_for_status()
r.encoding = "utf-8"
data = r.json()
print(data)  # 첫 응답 구조를 확인한 뒤 경로를 정한다
items = as_list(data["response"]["body"]["items"]["item"])
```

## 무엇이 바뀌었나
- 이미 인코딩된 키가 `requests`에서 한 번 더 인코딩되던 문제를 없앴다 (Decoding 키 + `params`).
- 키를 코드에 붙여 넣지 않고 환경변수로 받는다.
- JSON 응답을 명시하고(`_type` 등 파라미터 이름은 API 명세에서 확인), 결과가 1건일 때도 리스트로 다룬다.
- 첫 호출은 `numOfRows=1`로 구조부터 확인한다.
