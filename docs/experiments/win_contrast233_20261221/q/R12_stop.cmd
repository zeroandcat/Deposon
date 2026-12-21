sh
H=/root/autodl-tmp/work_contrast198; D=/root/autodl-tmp/contrast233_20261221
echo T_STOP $(date '+%F %T'); echo REMAIN_S $(( $(date -d '2026-12-21 19:50:21' +%s) - $(date +%s) ))
echo LASTLOG; tail -n 1 $D/fire233.log | cut -c1-160
echo REASON: 席侧止损·base 态（无注入上下文·最短态）自 18:55:40 起 >600 s 未完成·9 态合计必超 runner 预注册硬帽 19:50:21（余量约 44 min）→续跑必于硬帽中止且 0 读数出口→止损省卡时
kill -INT 4203; echo KILL_INT_RC=$?
for i in $(seq 1 30); do ps -p 4203 >/dev/null 2>&1 || break; sleep 2; done
ps -p 4203 >/dev/null 2>&1 && echo STILL_RUNNING || echo PROC_GONE
sleep 3
echo LEDGER; cat $H/run_ledger.jsonl | cut -c1-300
echo BUDGET; cat $H/readings/budget_log.json 2>&1 | tr -d '\n' | cut -c1-500; echo
echo LOGTAIL; tail -n 6 $D/fire233.log | cut -c1-240
echo FILES; ls -la $H $H/readings $H/a55 2>&1 | cut -c1-120
nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader
cd /root/autodl-tmp && tar czf $D/contrast233_pull.tgz work_contrast198 contrast233_20261221/fire233.log contrast233_20261221/profile233.json contrast233_20261221/preflight233.py && sha256sum $D/contrast233_pull.tgz | cut -c1-16,65- && ls -la $D/contrast233_pull.tgz
