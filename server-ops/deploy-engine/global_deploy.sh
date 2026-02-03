#!/bin/sh
TARGET_PROJECT=$1
ROOT_DIR="${PROJECT_ROOT:-/home/vml/projects/Monitoring_DL_TEST/projects}"
PROJECT_PATH="$ROOT_DIR/$TARGET_PROJECT"

echo "========================================"
echo "🚀 [Deploy Start] Target: $TARGET_PROJECT"

if [ ! -d "$PROJECT_PATH" ]; then
  echo "❌ Error: Project not found at $PROJECT_PATH"
  exit 1
fi

cd "$PROJECT_PATH"

# [NEW] Git 저장소인지 확인하고, 맞다면 최신 코드 업데이트
if [ -d ".git" ]; then
  echo "octocat: Git Repository detected. Pulling latest changes..."
  git pull origin main || echo "⚠️ Git pull failed (Local changes?)"
else
  echo "📂 Not a git repo. Skipping pull."
fi

# [기존] 컨테이너 실행
# --build 옵션은 Dockerfile이 변경되었을 때만 빌드를 수행하므로 효율적입니다.
echo "🔨 Check & Recreating containers..."
docker-compose up -d --build --remove-orphans

echo "✅ [Deploy Complete] $TARGET_PROJECT is ready!"
echo "========================================"