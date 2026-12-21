#!/usr/bin/env python3
# t05_recheck.py — T05 格升格面补验件（C5-a 采信 v1=horizon_slot_calc.py sha16 34a8537b·鲍勃新件·非已验面）
# 判据镜像 selftest_p3_driver.py t05()（L227-233·0 改判据）:
#   v1 --replay T0 链 → 期望 rc != 0 ∧ stderr 含 'unhashable type' ∧ stderr 含 'TypeError'
#   v1 缺位时原判据为 SKIP——本窗 v1 在位（C5-a 采信）→ 升格实跑
# T0 链 = selftest_p3_driver.py 内嵌副本（sha16 1531c9ab5f406ea2·写盘后自核）
import json, subprocess, sys, os, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
T0_LINES = [
    '{"ev":"inject","id":1,"tick":1,"key":"k0","text":"a"}', '{"ev":"inject","id":2,"tick":2,"key":"k1","text":"b"}',
    '{"ev":"inject","id":3,"tick":3,"key":"k2","text":"c"}', '{"ev":"inject","id":4,"tick":4,"key":"k3","text":"d"}',
    '{"ev":"gate","tick":5,"prefix":"k","k":8,"cT":100,"cA":10,"cP":50,"tx":[[1,100],[2,100]],"rj":[],"ph":[],"q":200}',
    '{"ev":"settle","tick":6,"epoch":1,"close":false,"snap":{}}']
T0_EXPECT_SHA16 = '1531c9ab5f406ea2'


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def main(v1path):
    ch = os.path.join(HERE, 'T0_在册事件形.jsonl')
    blob = ('\n'.join(T0_LINES) + '\n').encode('utf-8')
    t0_src = 'fresh'
    if os.path.exists(ch):
        got = open(ch, 'rb').read()
        if got != blob:
            print('T05-RECHECK-FAIL T0 链现存件与内嵌副本不一致（0 覆盖·fail-loud）', flush=True)
            return 2
        t0_src = 'existing'
    else:
        open(ch, 'wb').write(blob)
        got = blob
    t0_sha = sha16(got)
    vs = sha16(open(v1path, 'rb').read())
    r = subprocess.run([sys.executable, v1path, '--replay', ch], capture_output=True, text=True, timeout=120)
    ok = (r.returncode != 0 and 'unhashable type' in r.stderr and 'TypeError' in r.stderr)
    res = {'check': 'T05', 'v1': os.path.abspath(v1path), 'v1_sha16': vs,
           't0_file': os.path.basename(ch), 't0_sha16': t0_sha, 't0_sha16_expect': T0_EXPECT_SHA16,
           't0_match': t0_sha == T0_EXPECT_SHA16, 't0_src': t0_src,
           'rc': r.returncode, 'stderr_tail': r.stderr[-200:], 'ok': bool(ok),
           'predicate': "rc!=0 and 'unhashable type' in stderr and 'TypeError' in stderr（selftest_p3_driver.py t05 L232 镜像·0 改）",
           'c5a_note': 'C5=a 采信 horizon_slot_calc.py 34a8537b 即 v1（PI 2026-11-29 18:08 C 束）·结果 append-only'}
    out = os.path.join(HERE, 't05_recheck_result.json')
    json.dump(res, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('T05-RECHECK ok=%s rc=%d v1_sha16=%s t0_sha16=%s(expect %s)' % (ok, r.returncode, vs, t0_sha, T0_EXPECT_SHA16))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
