## EasyMCServer v1.3.1 · 빌드 6

[macOS 앱 ZIP 다운로드](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.1/EasyMCServer-macOS.zip) · [SHA-256](https://github.com/dohyahn/EasyMCServer-Release/releases/download/v1.3.1/EasyMCServer-macOS.zip.sha256)

### 변경 사항

- 성능 탭과 새 기록, CSV에서 TPS 측정을 제거했습니다. 기존 기록의 다른 항목은 유지합니다.
- MSPT는 로컬 JMX에서 읽습니다. 성능 측정용 명령이 서버 콘솔이나 로그에 남지 않습니다.
- 접속자 그래프의 눈금, 최댓값과 마우스를 올렸을 때의 인원은 모두 정수로 표시합니다.
- 실시간 MSPT와 Java 프로세스의 RAM 사용량을 1초 간격으로 갱신합니다.
- 콘솔의 서버 폴더와 실행용 Java 항목은 아이콘, 제목, 값의 시작 위치를 맞췄습니다.
- 실행용 Java 아래에서 서버별 JVM 인수를 편집할 수 있습니다. 힙 설정은 성능 탭과 공유하며 다음 실행 또는 재시작부터 적용됩니다.

### 사용 방법

- **v1.3.0에서 업데이트**하려면 EasyMCServer 메뉴의 **앱 업데이트 확인…**을 누른 뒤 다운로드와 설치를 진행하세요. 앱은 ZIP의 SHA-256과 Ed25519 서명을 확인합니다.
- **MSPT**를 보려면 서버 설정에서 `enable-jmx-monitoring`을 켜고 JDK 11 이상으로 서버를 재시작하세요. 서버가 JMX 틱 정보를 제공하지 않으면 값 옆에 안내가 표시됩니다.
- **JVM 인수**에는 `-Xms1G -Xmx4G -XX:+UseG1GC`처럼 입력합니다. 공백이 있는 값은 따옴표로 감싸세요. 실행 파일이나 `-jar`는 앱에서 지정합니다.

macOS 14 이상에서 Apple Silicon과 Intel Mac을 지원합니다. 직접 설치할 경우 ZIP을 풀고 `EasyMCServer.app`을 응용 프로그램 폴더로 옮기세요. 앱은 임시 코드 서명을 사용하며 Apple 공증은 받지 않았습니다.
