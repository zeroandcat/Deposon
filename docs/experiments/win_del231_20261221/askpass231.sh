#!/bin/sh
# 队231 askpass（仅引用变量名·0 值·队222 形制沿）。本件 0 入仓。
case "$1" in
  *sername*) echo "x-access-token" ;;
  *) printf '%s\n' "$DEPO_GH_PAT" ;;
esac
