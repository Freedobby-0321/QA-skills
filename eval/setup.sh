#!/usr/bin/env bash
# 샘플을 임시 git 저장소로 만들고 경로를 출력한다. 정답지는 복사하지 않는다.
set -euo pipefail
SRC="$(cd "$(dirname "$0")/meeting-room" && pwd)"
REPO="$(mktemp -d)/meeting-room"
mkdir -p "$REPO"
cd "$REPO"
git init -q
git symbolic-ref HEAD refs/heads/main
commit() { git add -A; git -c user.name=dev -c user.email=dev@example.com -c commit.gpgsign=false commit -qm "$1"; }
cp -R "$SRC/base/." .
commit "회의실 예약 기본 기능"
git checkout -qb feature/refund-policy
cp -R "$SRC/feature/." .
commit "feat: 환불 정책, 회원 할인, 대기열 추가"
echo "$REPO"
