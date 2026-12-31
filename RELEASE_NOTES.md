## EasyMCServer v1.3.3 · 빌드 8

[macOS 앱 ZIP 다운로드](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.3/EasyMCServer-macOS.zip) · [SHA-256](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.3/EasyMCServer-macOS.zip.sha256)

### 자동화 탭 정렬

예약 작업, 백업, 실행 기록이 비어 있어도 서버 이름과 탭이 다른 화면과 같은 높이에 표시됩니다.

### 서버 실행 중 Mac 잠자기 방지

- **앱 설정 → 일반 → 전원 관리**에서 변경할 수 있으며 기본값은 켜짐입니다. 서버를 시작하면 상태 표시 옆에 달 아이콘이 나타납니다.
- 재시작과 백업 후 재시작 중에도 자동 잠자기 방지를 유지하고 마지막 서버가 종료되면 해제합니다. macOS 전원 설정은 바뀌지 않습니다.
- 화면은 꺼질 수 있으며 배터리 소모가 늘 수 있습니다. MacBook 덮개를 닫거나 직접 잠자기를 선택하면 서버가 일시 정지될 수 있습니다.

### 클릭으로 JVM 인수 편집

**콘솔 → JVM 인수 → 편집…**에서 9개 구성과 개별 메모리, GC, 시스템 속성 예시를 선택하세요. 개별 옵션은 다시 누르면 제거됩니다. 지원 여부와 메모리 사용 안내를 확인하고 저장하세요. 실행 중인 서버에는 다음 시작 때 적용하거나 저장 후 재시작할 수 있습니다.

### 업데이트 및 설치

v1.3.0, v1.3.1, v1.3.2 사용자는 **EasyMCServer → 앱 업데이트 확인… → 다운로드 → 설치 및 재실행…**을 선택하세요. 앱이 ZIP의 SHA-256과 Ed25519 서명을 검사합니다.

macOS 14 이상에서 Apple Silicon과 Intel Mac을 지원합니다. 직접 설치할 경우 ZIP을 풀고 `EasyMCServer.app`을 응용 프로그램 폴더로 옮기세요. 앱은 임시 코드 서명을 사용하며 Apple 공증은 받지 않았습니다.
