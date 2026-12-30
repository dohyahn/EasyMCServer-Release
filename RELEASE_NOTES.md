# EasyMCServer v1.3.0

macOS 14 이상에서 Minecraft Java Edition 서버를 관리할 수 있는 앱입니다. Apple Silicon과 Intel Mac을 모두 지원합니다.

## 새 기능

- 서버별 CPU, RAM, TPS, MSPT, 디스크 사용량 및 가동 시간 표시, 그래프와 CSV 내보내기
- 재시작, 백업, 공지, 서버 명령의 예약 실행과 실행 기록
- ZIP 백업, 무결성 확인, 보관 정책 및 복원
- 이 공개 저장소의 GitHub Releases를 확인하고 서명을 검증하는 앱 업데이트 기능

## 설치

`Minecraft-Server-Manager-macOS.zip`을 다운로드하고 압축을 풀어 `Minecraft Server Manager.app`을 응용 프로그램 폴더에 옮기세요.

이 앱은 임시 코드 서명으로 빌드했으며 Apple 공증은 받지 않았습니다. 업데이트 파일은 앱에 포함된 Ed25519 공개키로 검증합니다.

소스 코드와 macOS 빌드 테스트는 [EasyMCServer](https://github.com/dohyahn/EasyMCServer)에 있습니다.
