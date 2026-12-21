# AI Infrastructure Suite

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <strong>한국어</strong> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.ar.md">العربية</a>
</p>

**이식 가능하고 거버넌스가 적용되며 측정 가능하고 벤더 중립적인 AI 인프라를 위한 통합 설치 도구이자 호환성 계층.**

> 이 문서는 영어 [README](README.md)를 번역한 요약본이며, 내용은 영어판이 우선합니다. 마지막 동기화: 2026-12-21. 원어민의 번역 개선을 환영합니다.

Beta · Apache-2.0 · Python 3.11~3.13 · 최신 버전: [![ai-infrastructure-suite](https://img.shields.io/pypi/v/ai-infrastructure-suite.svg?label=ai-infrastructure-suite)](https://pypi.org/project/ai-infrastructure-suite/)

## 개요

`ai-infrastructure-suite`는 Linux of AI 생태계의 가벼운 메타패키지입니다. 명령 하나로 7개의 독립 구성 요소를 설치하고, 무엇이 설치되었는지, 버전이 맞는지, 무엇을 처리해야 하는지 알려 주는 작은 진단 계층을 제공합니다. 7개 프로젝트의 **비즈니스 로직은 전혀 포함하지 않습니다**. 설치하고 설명하고 진단할 뿐이며, 각 구성 요소는 계속 독립적으로 설치하고 사용할 수 있습니다. 벤더 이탈 보고서(`ai-suite exit-report`)도 제공합니다.

이 프로젝트는 [Linux of AI](https://github.com/sekacorn/Linux-of-Ai) 생태계의 일부이며 단독으로도 사용할 수 있습니다. Linux of AI는 독립 오픈소스 프로젝트로, Linux Foundation과 제휴, 보증, 후원 관계가 없습니다.

## 기능

- 단계적 추가 기능(`benchmarking`, `local`, `governance`, `observability`, `full`)을 갖춘 하나의 설치 진입점. 기본 설치는 가볍게 유지
- 실제로 공개된 버전을 기준으로 맞춘 버전 범위
- `ai-suite doctor`: 각 구성 요소를 `ok`, `missing`, `incompatible`, `import_error`, `optional`, `not_checked`, `unknown`으로 분류
- 계층별 호환성 보고: 설치, 임포트, CLI, 오프라인 계약, 실시간 런타임을 나누어 보고하며 하나의 초록색 체크로 합치지 않습니다
- 벤더 이탈 보고서: 벤더를 떠나기 어려운 정도를 12개 벡터로 평가(0 = 가장 이식성 높음, 100 = 가장 강하게 종속됨 또는 증거 없음). 각 행에 스캐너가 직접 다시 실행한 검사와 attested로 남는 주장을 표시
- 스위트는 진단 전용입니다. 모델을 실행하지 않으며, 복원은 결정론적인 오프라인 모의 프로필에 대한 검증일 뿐 실제 벤더 복원이 아닙니다. 재임베딩 품질은 **이웃 일치도**(neighborhood agreement)로 측정하며 검색 품질이 아닙니다

## 설치

```bash
pip install ai-infrastructure-suite
pip install "ai-infrastructure-suite[full]"
```

## 빠른 시작

```bash
ai-suite info
ai-suite doctor
ai-suite compatibility
ai-suite exit-report MANIFEST --json
```

## 한계

- 7개 구성 요소 간의 실시간 런타임 연동은 이 패키지에서 테스트하지 않으며 주장하지도 않습니다(`live_runtime`은 항상 `not_checked`).
- 설치되었다고 동작하는 것은 아닙니다. CLI 계층은 메타데이터만 읽고 아무것도 실행하지 않습니다.
- 임포트 검사는 서드파티 패키지의 임포트 시점 코드를 실행합니다. 허용할 수 없다면 `--no-imports`를 사용하세요.
- pip 이상의 무결성 검증(서명 확인, 해시 고정)은 하지 않으며, 구성 요소의 보안을 감사하지 않습니다.
- `ai-suite`는 진단만 하고 수리하지 않습니다. 이탈 보고서는 법률 자문이 아닙니다.

## 보안

공개된 보안 권고가 없습니다.

취약점은 Security 탭의 **Report a vulnerability**(GitHub 비공개 취약점 보고)로 알려 주세요. 공개 issue는 사용하지 마세요. 자세한 내용은 [SECURITY.md](SECURITY.md)를 참고하세요.

## 전체 문서 (영어)

명령어, 설정, API, 전체 한계 목록은 영어 [README](README.md)를 참고하세요.

## 라이선스

[Apache License 2.0](LICENSE)을 따릅니다.
