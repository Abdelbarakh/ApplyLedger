# ApplyLedger

개발 중 · 보관본

읽기 전용 Gmail 또는 MBOX에서 메일을 가져와 로컬 SQLite와 Excel 보고서로 정리합니다.

## 문제
여러 메일 대화와 계정에서 지원 결과를 놓칠 수 있습니다.

## 솔루션
규칙 기반 분류와 중복 제거로 Excel 보고서를 생성합니다. 클라우드 메일 DB는 없습니다.

## 검증
기존 테스트 7개 통과, 합성 데이터 Excel 내보내기 성공. Gmail 및 Windows 미검증.

## 로컬 사용 방법
의존성을 설치하고 합성 데이터 데모를 실행합니다. 실제 메일은 필요 없습니다.

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## 제한 사항 및 로드맵
최신 로컬 버전을 복구하고 OAuth, Windows 및 분류를 검증합니다. 운영 준비를 주장하지 않습니다.
