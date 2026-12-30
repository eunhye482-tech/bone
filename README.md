# 인체 암기장

마사지사 공부용 휴대폰 해부학 암기 앱입니다. 뼈, 관절, 인대, 근육, 신경, 림프 502항목을 위치 그림과 함께 외웁니다.

- 찾아보기, 암기 카드, 퀴즈가 있습니다.
- 설치할 것이 없는 웹 페이지입니다. `index.html`이 앱이고, `data.json`(설명)과 `img/`(그림)를 불러옵니다.
- 컴퓨터에서 열려면 이 폴더에서 `python3 -m http.server`를 실행하고 `http://localhost:8000`으로 들어갑니다. `index.html`을 두 번 눌러서는 자료를 불러오지 못합니다.

공부용 자료이며 진단이나 치료에 쓰지 않습니다. 뼈, 뇌신경, 머리·몸통의 관절과 인대 설명, 한국어 새 용어는 아직 공식 자료와 대조하지 않았습니다.

## 내용 고치기

`data/*.txt`에 한 줄에 한 항목씩, `|`로 나누어 적혀 있습니다. 그림 이름 앞의 `~`는 모형에 없는 구조라서 관련된 뼈나 근육을 옅게 칠한다는 뜻입니다.

```bash
git clone https://github.com/nqwrc/3d-anatomy ../3d-anatomy   # 3D 모형
cd tools && npm install
python3 build.py                                   # 원본 읽기
CHROME=/path/to/chrome node render.mjs muscle      # 그림 만들기 (계통별, 생략하면 전부)
python3 pack.py                                    # data.json 만들기
```

영어 이름을 바꾸면 항목 번호가 바뀌어 외운 기록이 끊깁니다.

## 그림 출처

- BodyParts3D - The Database Center for Life Science - CC-BY-SA 2.1 Japan
- Z-Anatomy - The open source atlas of anatomy - CC-BY-SA 4.0
- Cranial Nerves and Foramina - by University of Dundee, CAHID - CC-BY 4.0

위 모형에 색을 입혀 새로 그렸으며, `img/`의 그림은 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)입니다. 상업적 이용이 금지된 속귀·콩팥 모형은 쓰지 않았습니다.
