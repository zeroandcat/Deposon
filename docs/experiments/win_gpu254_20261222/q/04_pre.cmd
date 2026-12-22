ls -la /root/autodl-tmp/nl193_20261220/ /root/autodl-tmp/nl193_20261220/mcp /root/autodl-tmp/nl193_20261220/mocks 2>&1 | head -30
echo "== model sha"; sha256sum /root/autodl-tmp/models/Qwen3-0.6B/model.safetensors | cut -c1-16
echo "== fuse"; ls -la /root/autodl-tmp/fuse 2>&1 | head -20
echo "== guard suite"; ls -la /root/autodl-tmp/guard176_patch_20261220 2>&1 | head; ls -d /root/autodl-tmp/*guard* /root/autodl-tmp/*watchstack* 2>/dev/null
echo "== torch"; . /root/autodl-tmp/premod172/env_premod172.sh; python3 -c "import torch;print(torch.__version__, torch.cuda.is_available())"
echo "== fire212 ledger tail"; tail -3 /root/autodl-tmp/fire212_20261221/run_ledger.jsonl | cut -c1-300
ls /root/autodl-tmp/fire212_20261221/readings /root/autodl-tmp/fire212_20261221/runners
