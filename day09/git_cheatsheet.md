# Day09 Git/GitHub 최소 명령 (VS Code 터미널)

처음 한 번
```bash
git config --global user.name "내 이름"
git config --global user.email "GitHub 가입 이메일"
```

내 프로젝트를 GitHub에 올리기 (GitHub에서 빈 저장소 `sales-report-app` 를 먼저 만든다)
```bash
git init
git add .
git status            # ← .env, .venv, outputs 가 목록에 없어야 한다!
git commit -m "판매 리포트 앱 첫 버전"
git branch -M main
git remote add origin https://github.com/내아이디/sales-report-app.git
git push -u origin main
```

고친 뒤 다시 올리기
```bash
git add .
git commit -m "무엇을 고쳤는지 한 줄"
git push
```

푸시 전에 3가지 확인
1. `git status` 에 `.env` 가 보이면 멈춘다 → `.gitignore` 에 `.env` 추가 후 다시 확인
2. 실제 고객·회사 데이터가 없는지
3. README 의 실행 방법대로 다른 사람이 실행할 수 있는지

실수로 키를 올렸다면: 파일을 지우는 것으로는 부족합니다. **키를 즉시 폐기(재발급)** 하고 강사에게 알립니다.
