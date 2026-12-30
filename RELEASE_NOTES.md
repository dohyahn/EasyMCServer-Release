## EasyMCServer v1.3.2 · 빌드 7

[macOS 앱 ZIP 다운로드](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.2/EasyMCServer-macOS.zip) · [SHA-256](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.2/EasyMCServer-macOS.zip.sha256)

### 성능 탭에서 JMX 모니터링 활성화

- **성능 → MSPT → JMX 모니터링 활성화**를 누르면 앱이 확인 후 해당 서버의 `enable-jmx-monitoring`을 켭니다.
- 실행 중에는 **활성화 후 재시작**과 **다음 시작 시 적용** 중에서 선택할 수 있습니다. 중지된 서버는 설정만 저장합니다.
- 연결 상태와 지원 여부를 MSPT 그래프 안에서 확인할 수 있습니다. 연결에 실패하면 **다시 시도**를 누르세요.
- 첫 측정은 로컬 JMX 연결이 완료된 다음부터 시작합니다. 사용 중인 서버와 호환되는 JDK 11 이상과 JMX 틱 통계를 지원하는 Minecraft 1.16 이상 서버가 필요합니다.

### 설치된 앱 버전 표시

사이드바 왼쪽 하단의 **앱 설정** 아래에 설치된 버전이 표시됩니다. 마우스를 올리면 빌드 번호도 확인할 수 있습니다.

### 업데이트 및 설치

v1.3.0과 v1.3.1 사용자는 **EasyMCServer → 앱 업데이트 확인… → 다운로드 → 설치 및 재실행…**을 선택하세요. 앱이 다운로드한 ZIP의 SHA-256과 Ed25519 서명을 검사합니다.

macOS 14 이상에서 Apple Silicon과 Intel Mac을 지원합니다. 직접 설치할 경우 ZIP을 풀고 `EasyMCServer.app`을 응용 프로그램 폴더로 옮기세요. 앱은 임시 코드 서명을 사용하며 Apple 공증은 받지 않았습니다.
