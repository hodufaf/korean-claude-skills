# 기여 가이드

**스킬 하나 = PR 하나.** 10~30분이면 첫 기여를 끝낼 수 있게 만들었습니다.

## 3단계로 끝내기

1. 이 저장소를 Fork 합니다.
2. `template/` 폴더를 `skills/<스킬-이름>/` 으로 복사하고 `SKILL.md`를 채웁니다.
3. `python3 scripts/validate.py` 를 돌려 통과하면 PR을 엽니다.

```bash
cp -r template skills/my-new-skill
# skills/my-new-skill/SKILL.md 편집
python3 scripts/validate.py --fix-readme
```

`--fix-readme` 옵션은 README의 스킬 목록 표를 자동으로 갱신합니다.

## 규칙

- **폴더 이름 = frontmatter의 `name`** (소문자, 숫자, 하이픈만. 예: `naver-blog-seo`)
- `description`은 "언제 쓰는지"를 한 문장으로. 1024자 이하, `<` `>` 금지.
- 본문은 Claude가 따라 할 수 있는 구체적 절차로. "잘 써라"보다 "제목은 25자 이내, 핵심 키워드는 앞쪽에"가 좋습니다.
- 예시(좋은 예 / 나쁜 예)를 최소 하나 넣어주세요.
- 법·세금·의료처럼 바뀌는 정보는 **기준 날짜와 공식 출처 링크**를 적고, 확정적 조언 대신 확인 절차를 쓰세요.
- 스크립트를 넣을 땐 외부 의존성 없이 돌거나, 필요한 패키지를 SKILL.md에 적어주세요.
- 개인정보, API 키, 남의 저작물(가사·기사 원문 등)은 넣지 마세요.

## 기존 스킬 개선도 환영

오탈자 수정, 예시 추가, 최신 정보 반영도 모두 좋은 PR입니다.

## 리뷰

메인테이너가 보통 48시간 안에 리뷰합니다. 머지되면 README 기여자 목록에 추가됩니다.

---

**English:** One skill per PR. Copy `template/` to `skills/<name>/`, fill in `SKILL.md`, run `python3 scripts/validate.py`, open a PR.
