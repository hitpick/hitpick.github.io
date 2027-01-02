#!/bin/bash
# 사이트 올리기: ./deploy.sh "무엇을 바꿨는지"
set -e; cd "$(dirname "$0")"
API=https://hitpick-api.hitpick.workers.dev VAPID=BIs-vFQ2BqaoMpfYmC_ufuIPQ48rLRhJMxBTcu2bSlXMowoR3RrgkiemxEoNOBuZyMYnvnQ-0WEyjvsGIQRb-e4 SITE=https://hitpick.github.io OPEN=1 python3 build.py; python3 links.py | tail -1
R=/home/claude/hitpick.github.io; cd $R; git pull -q --rebase origin main; find . -mindepth 1 -maxdepth 1 ! -name .git ! -name .github ! -name README.md ! -name .nojekyll -exec rm -rf {} +; cp -r /home/claude/spec/site/dist/. .; python3 .github/seo.py > /dev/null; (cd /home/claude/spec/site; python3 check.py)
git add -A; git -c user.name=hitpick -c user.email=hitpick@users.noreply.github.com commit -qm "$1" -m "Co-Authored-By: Claude <noreply@anthropic.com>"; git push -q origin main; git log --oneline -1
