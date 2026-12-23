# 🇰🇷 korean-claude-skills

**한국에서 일하는 사람을 위한 Claude 스킬 모음.**
네이버 블로그, 공공데이터포털, 맞춤법, 한국식 비즈니스 문서처럼 해외 스킬 모음에는 없는 것들을 모읍니다.

> Claude skills for the Korean ecosystem — Naver, public-data APIs, Korean spelling, Korean business writing, and more.
> English summary at the bottom.

[![validate](https://github.com/hodufaf/korean-claude-skills/actions/workflows/validate.yml/badge.svg)](./.github/workflows/validate.yml)
![skills](https://img.shields.io/badge/skills-7-blue)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](./CONTRIBUTING.md)

---

## 왜 만들었나

Claude 스킬(SKILL.md)은 강력하지만, 공개된 스킬은 대부분 영어권 업무를 기준으로 만들어져 있습니다.
"네이버 검색에 맞는 블로그 구조", "공공데이터포털 인증키 오류 처리", "띄어쓰기 검수"처럼
한국에서 매일 부딪히는 일은 각자 프롬프트를 다시 짜야 했죠. 이 저장소는 그걸 한곳에 모읍니다.

## 설치

```bash
git clone https://github.com/hodufaf/korean-claude-skills.git
# Claude Code: 원하는 스킬 폴더를 ~/.claude/skills/ 로 복사
cp -r korean-claude-skills/skills/korean-spelling-review ~/.claude/skills/
```

Claude 앱에서는 스킬 폴더를 zip으로 묶어 **설정 → 스킬**에서 업로드하면 됩니다.

## 스킬 목록

<!-- SKILLS:START -->
| 스킬 | 설명 |
|---|---|
| [korean-business-email](skills/korean-business-email/SKILL.md) | 한국 직장 문화에 맞는 존댓말 비즈니스 메일, 공문, 사과·거절·독촉 메일을 쓸 때 사용한다. |
| [korean-commit-convention](skills/korean-commit-convention/SKILL.md) | 한국어 커밋 메시지, PR 설명, 이슈를 일관된 규칙으로 작성할 때 사용한다. |
| [korean-number-date-format](skills/korean-number-date-format/SKILL.md) | 금액, 날짜, 전화번호, 주소, 단위를 한국 표기 관례에 맞게 쓰거나 변환할 때 사용한다. |
| [korean-spelling-review](skills/korean-spelling-review/SKILL.md) | 한국어 글의 맞춤법, 띄어쓰기, 외래어 표기, 어색한 번역투를 검수하고 고칠 때 사용한다. |
| [korean-subtitle-style](skills/korean-subtitle-style/SKILL.md) | 유튜브 영상이나 쇼츠용 한글 자막을 쓰거나 기존 SRT의 문구와 줄바꿈을 다듬을 때 사용한다. |
| [naver-blog-seo](skills/naver-blog-seo/SKILL.md) | 네이버 블로그 검색 노출을 노린 글의 제목, 구조, 키워드 배치를 기획하거나 검수할 때 사용한다. |
| [public-data-api](skills/public-data-api/SKILL.md) | 공공데이터포털(data.go.kr) Open API를 호출하는 코드를 짜거나 인증키·응답 오류를 해결할 때 사용한다. |
<!-- SKILLS:END -->

각 스킬 폴더의 `examples.md`에 그 스킬을 적용한 전후 비교 예시가 있습니다.

## 만들어 주세요 (스킬 요청)

아래는 아직 없는 스킬입니다. **하나 골라서 PR 하나로 끝낼 수 있어요.** 항목마다 `good first issue` 이슈가 있습니다. 👉 [기여 가이드](./CONTRIBUTING.md)

- [ ] [`hwp-handling`](../../issues/1) — HWP/HWPX 문서 다루기 가이드
- [ ] [`tistory-post`](../../issues/2) — 티스토리 글 구조와 SEO
- [ ] [`kakao-alimtalk-copy`](../../issues/3) — 알림톡 템플릿 심사 통과 문구
- [ ] [`korean-resume`](../../issues/4) — 한국식 이력서·자기소개서 항목별 작성
- [ ] [`korean-tax-basics`](../../issues/5) — 종합소득세·부가세 신고 일정과 서류 체크리스트
- [ ] [`korean-privacy-notice`](../../issues/6) — 개인정보 처리방침 초안 구조
- [ ] [`naver-smartstore-listing`](../../issues/7) — 스마트스토어 상품명·상세페이지
- [ ] [`korean-legal-date`](../../issues/8) — 법정 기한·영업일 계산 규칙
- [ ] [`korean-gov-form`](../../issues/10) — 정부24·홈택스 서식 작성 도우미

원하는 스킬이 목록에 없으면 [스킬 요청 이슈](../../issues/new?template=skill-request.yml)를 열어주세요.

## 기여자

<!-- ALL-CONTRIBUTORS-LIST:START -->
첫 기여자가 되어주세요!
<!-- ALL-CONTRIBUTORS-LIST:END -->

## 라이선스

MIT

---

### English

A curated collection of Claude Agent Skills for work in Korea: Naver blog SEO, data.go.kr APIs, Korean spelling review,
Korean business email etiquette, Korean number/date conventions, and more. Each skill is a single folder with a `SKILL.md`.
Contributions are one skill per PR — see [CONTRIBUTING.md](./CONTRIBUTING.md). Skills may be written in Korean or English.
