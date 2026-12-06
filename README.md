# 경혈 3D 아틀라스

피부·근육·뼈 3D 모델 위에 경혈 위치를 표시한 학습용 페이지.

- 혈 위치: 원광대학교 경혈학교실 강의자료의 정의로 계산
- 3D 모델: [Z-Anatomy](https://www.z-anatomy.com/) (BodyParts3D 기반), CC BY-SA 4.0.
  이 저장소의 `anatomy.bin.gz`는 Z-Anatomy 모델을 단순화·변환한 것으로, 같은 CC BY-SA 4.0 조건을 따릅니다.
- 라이브러리: three.js (MIT)

## 배포할 때

커밋하기 전에 `python3 tools/bump-version.py`를 실행합니다. 버전 번호를 `index.html`(BUILD), `version.txt`, `sw.js`(CACHE) 세 곳에 같이 넣어서,
30분 넘게 비워 둔 탭이 돌아왔을 때 새 버전이면 자동으로 새로고침되고 오프라인 저장본도 새로 받게 합니다.
