---
name: public-data-api
description: 공공데이터포털(data.go.kr) Open API를 호출하는 코드를 짜거나 인증키·응답 오류를 해결할 때 사용한다.
---

# 공공데이터포털 Open API

## 절차
1. 사용자가 쓰려는 **API 이름과 상세 페이지 링크**를 받는다. 엔드포인트와 파라미터는 API마다 다르므로 추측하지 말고 상세 페이지의 명세를 기준으로 한다.
2. 인증키는 **환경변수**로 받는다 (`DATA_GO_KR_KEY`). 코드나 채팅에 키를 붙여 넣지 않게 안내한다.
3. 아래 공통 함정을 먼저 처리한 코드를 쓴다.
4. 첫 호출은 `numOfRows=1`로 해서 응답 구조를 확인한 뒤 확장한다.

## 공통 함정
| 증상 | 흔한 원인 | 해결 |
|---|---|---|
| `SERVICE_KEY_IS_NOT_REGISTERED_ERROR` | 키 인코딩 문제, 또는 승인 직후 반영 지연 | Encoding 키/Decoding 키 중 하나만 쓰고, 라이브러리가 다시 인코딩하지 않게 한다. 신청 직후면 시간을 두고 재시도 |
| 응답이 XML로 옴 | 기본값이 XML인 API가 많음 | `_type=json` 또는 `returnType=json` 등 명세의 파라미터 확인 |
| 결과가 1건이면 리스트가 아니라 객체 | XML→JSON 변환 특성 | 항상 리스트로 감싸는 정규화 함수 사용 |
| 한글 깨짐 | 인코딩 | 응답 `encoding`을 명시 (`utf-8`) |
| 트래픽 초과 | 개발계정 일일 한도 | 캐시, 페이지 크기 조절, 운영계정 신청 |

## 파이썬 기본 골격

```python
import os, requests

KEY = os.environ["DATA_GO_KR_KEY"]  # Decoding 키를 넣는다

def call(url: str, **params) -> dict:
    # requests가 params를 인코딩하므로 Decoding 키를 사용
    params = {"serviceKey": KEY, **params}
    r = requests.get(url, params=params, timeout=15)
    r.raise_for_status()
    r.encoding = "utf-8"
    if r.text.lstrip().startswith("<"):
        raise RuntimeError("XML 응답: JSON 파라미터 확인 또는 오류 메시지 확인\n" + r.text[:500])
    return r.json()

def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]
```

`response.body.items.item` 처럼 깊은 경로는 API마다 다르니, 첫 응답을 출력해 확인한 뒤 경로를 정한다.

## 예시

**나쁜 예**
```python
url = f"{BASE}?serviceKey={ENCODING_KEY}"
requests.get(url, params={"pageNo": 1})  # 이미 인코딩된 키가 한 번 더 인코딩됨 → 미등록 키 오류
```

**좋은 예**
```python
call(BASE, pageNo=1, numOfRows=1, _type="json")  # Decoding 키 + params 전달
```

## 참고
- 공공데이터포털: https://www.data.go.kr
