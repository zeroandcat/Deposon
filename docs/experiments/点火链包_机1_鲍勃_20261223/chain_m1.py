#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""chain_m1.py — 机1(:41995) 全套实验点火链包一键编排器（队310·鲍勃·2026-12-23）

红线内嵌：
  * 凭据 0 内嵌：SSH/SCP 命令前缀由执行席运行时经 --ssh-cmd/--scp-cmd 传入（即用即弃·0 落盘·0 回显）
  * 守护/报信腿＝队308 产出指针（本件仅记录在位布尔·0 取值·0 重挂）
  * 0 嵌硬帽派生自停〔A.59〕：运行中的项一律 0 中途终止；余量门只在「点火前」规划面判一次
  * 空转硬门〔PI 11:20 帧·主控钉甲读〕：每开机窗口 点火前已耗空转 + 跑毕后预留段 ≤ idle_hard_gate_s 方点火
  * fail-loud：钉核不合拒跑 rc=2；余量门不达拒点火 rc=3；机上无 GPU rc=4
  * 读数 0 预填：干跑出口件一律标「非读数」
用法：
  CPU 干跑（本地）：python3 chain_m1.py --dry-run --out <目录>
  有卡执行（本地编排·机上实跑）：python3 chain_m1.py --run --ssh-cmd '<ssh 前缀>' --scp-cmd '<scp 前缀>' --out <目录> [--no-shutdown]
"""
import argparse
import hashlib
import json
import os
import shlex
import socket
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
MANIFEST_NAME = "CHAIN_MANIFEST.json"
LEDGER_NAME = "卡时台账_空转段实用段分列_机1_链包_队310"


def sha16(path, chunk=1 << 20):
    """分块流式 sha256（队307 教训：大件禁整件 read()）·返回前 16 位"""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            b = fh.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()[:16]


def now():
    return time.strftime("%H:%M:%S")


def epoch():
    return time.time()


def fail(code, msg):
    sys.stderr.write("[fail-loud] %s\n" % msg)
    sys.exit(code)


def load_manifest():
    mp = os.path.join(HERE, MANIFEST_NAME)
    if not os.path.isfile(mp):
        fail(2, "CHAIN_MANIFEST.json 缺位")
    with open(mp, "r", encoding="utf-8") as fh:
        return json.load(fh)


def verify_local_pins(man):
    """逐项 sha 钉核（本地取用件）·不合即拒跑"""
    bad = []
    for it in man["items"]:
        for pin in it.get("local_pins", []):
            p = os.path.join(REPO, pin["path"])
            if not os.path.isfile(p):
                bad.append("%s 缺位 %s" % (it["id"], pin["path"]))
                continue
            got = sha16(p)
            if got != pin["sha16"]:
                bad.append("%s 钉漂移 %s 期望 %s 实得 %s" % (it["id"], pin["path"], pin["sha16"], got))
    return bad


def plan_summary(man):
    ready = [it for it in man["items"] if it.get("readiness") == "READY"]
    slots = [it for it in man["items"] if it.get("readiness") == "SLOT"]
    blocked = [it for it in man["items"] if it.get("readiness") == "BLOCKED"]
    pre = man["timeline_budget_s"]
    budget_used = sum(pre[k] for k in ("boot_to_tcp", "auth", "anchor_pin_guard", "reserve_post"))
    return ready, slots, blocked, budget_used


def idle_gate(man, idle_elapsed):
    """点火前余量门（规划面·仅此一处）·返回 (ok, 说明)"""
    need = idle_elapsed + man["timeline_budget_s"]["reserve_post"]
    ok = need <= man["idle_hard_gate_s"]
    return ok, "已耗空转 %.0f s + 跑毕后预留 %d s = %.0f s  %s 硬门 %d s" % (
        idle_elapsed, man["timeline_budget_s"]["reserve_post"], need, "≤" if ok else ">", man["idle_hard_gate_s"])


def remote(ctx, cmd, check=False, timeout=120):
    """经运行时传入的 ssh 前缀在机上执行·输出原样返回·凭据 0 经本件"""
    full = ctx["ssh_cmd"] + " " + shlex.quote(cmd)
    p = subprocess.run(full, shell=True, capture_output=True, text=True, timeout=timeout)
    if check and p.returncode != 0:
        fail(5, "远端命令失败 rc=%d：%s" % (p.returncode, cmd[:80]))
    return p


def tcp_open(host, port, timeout=4):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def pull(ctx, remote_glob, local_dir):
    """提取式拉回（按项 globs）·失败不中断链·记事件
    [修正·队325·鲍勃] 单串整体 quote（"u@h:a/* b/*"）→逐 glob 分列各自 quote（u@h:a/* u@h:b/* …）
    依据＝CPU 干跑复现（win_chain325_20261223/pulltest325_out.json·本地假 scp·非真 scp）：
      旧协议语义＝仅首词作源（静默漏拉）／SFTP 语义＝含空格整串无匹配 rc=1
    逐 glob 分次 scp：一条 glob 失败不拦其余·返回 rc=首个非 0·err 载「失败数/总数＋末错」
    局限：glob 内路径含空格、brace {a,b} 展开形不在本件支持面→出口件用空格分隔的多条单 glob"""
    globs = remote_glob.split()
    if not globs:
        return 2, "remote_out_glob 为空·0 拉回"
    os.makedirs(local_dir, exist_ok=True)
    nfail, rc_first, err_last = 0, 0, ""
    for g in globs:
        full = ctx["scp_cmd"] + " -r " + shlex.quote(ctx["remote_user_host"] + ":" + g) + " " + shlex.quote(local_dir)
        p = subprocess.run(full, shell=True, capture_output=True, text=True, timeout=1800)
        if p.returncode != 0:
            nfail += 1
            if rc_first == 0:
                rc_first = p.returncode
            err_last = (p.stderr or "").strip()[-300:]
    if nfail:
        return rc_first, "glob 拉回失败 %d/%d（其余已拉·链不中断）·末错：%s" % (nfail, len(globs), err_last)
    return 0, "glob 拉回 %d/%d OK" % (len(globs), len(globs))


class Ledger(object):
    """卡时台账＝空转段/实用段分列·段级可溯〔A.36〕"""

    def __init__(self, out_dir, window_no):
        self.rows = []
        self.path = os.path.join(out_dir, "%s_%s.md" % (LEDGER_NAME, window_no))

    def add(self, seg, t0, t1, nature, note):
        self.rows.append((seg, t0, t1, max(0, int(round(t1 - t0))), nature, note))

    def dump(self, extra):
        idle = sum(r[3] for r in self.rows if r[5] in ("空转", "点火前准备(计入空转门)", "跑毕后预留段(计入空转门)"))
        useful = sum(r[3] for r in self.rows if r[5] == "GPU实用")
        other = sum(r[3] for r in self.rows) - idle - useful
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write("\n## 窗口段表（落盘 %s）\n\n| 段 | 起 | 止 | 秒 | 性质 | 说明 |\n|---|---|---|---:|---|---|\n" % now())
            for r in self.rows:
                fh.write("| %s | %s | %s | %d | %s | %s |\n" % (r[0], time.strftime("%H:%M:%S", time.localtime(r[1])),
                                                             time.strftime("%H:%M:%S", time.localtime(r[2])), r[3], r[4], r[5]))
            fh.write("\n- 空转口径合计（点火前＋跑毕后预留·实用 0 计）＝**%d s**｜GPU 实用 ＝ %d s｜其他（认证等）＝ %d s\n" % (idle, useful, other))
            fh.write("- %s\n" % extra)
        return idle, useful, other


def run_machine(man, args, out_dir):
    if not args.ssh_cmd or not args.scp_cmd:
        fail(2, "--run 须运行时传入 --ssh-cmd/--scp-cmd（凭据 0 内嵌·即用即弃）")
    ctx = {"ssh_cmd": args.ssh_cmd, "scp_cmd": args.scp_cmd, "remote_user_host": args.remote_user_host}
    host, port = args.tcp_host, int(args.tcp_port)
    win_no = time.strftime("%Y%m%d_%H%M%S")
    led = Ledger(out_dir, win_no)
    events = []

    # ① 连机（TCP 1 试）
    t_tcp = epoch()
    if not tcp_open(host, port):
        fail(4, "机1 TCP 1 试 refused/不可达·重开归平台侧〔A.37〕·0 重试")
    led.add("S0 PID1→TCP_OPEN", 0, 0, "待机上钟回填", "接令前空转段＝以机上 /proc/1 启动时刻回填")
    events.append(("tcp_open", now()))

    # ② 实锚＋PID1 回填 S0
    t_auth = epoch()
    p = remote(ctx, "stat -c %Y /proc/1", check=True)
    try:
        pid1 = float(p.stdout.strip())
        led.rows[0] = ("S0 PID1→TCP_OPEN(接令前)", pid1, t_tcp, int(t_tcp - pid1), "空转", "机上钟 /proc/1 启动时刻→TCP_OPEN")
    except ValueError:
        events.append(("pid1_unavailable", "S0 未回填·如实列"))
    led.add("S1 认证", t_auth, epoch(), "认证", "SSH 唯一认证段")

    # ③ 卡/守护/报信腿/钉核（点火前准备）
    t_anchor = epoch()
    g = remote(ctx, "nvidia-smi --query-gpu=name,memory.used,memory.total --format=csv,noheader")
    if g.returncode != 0 or not g.stdout.strip():
        fail(4, "nvidia-smi 无卡/不可用：%s" % (g.stderr.strip()[-120:]))
    samples = [remote(ctx, "nvidia-smi --query-gpu=memory.used --format=csv,noheader").stdout.strip() for _ in range(3)]
    events.append(("nvidia_smi_pre", samples))
    sig = remote(ctx, "pgrep -fc drv308 || true").stdout.strip()
    events.append(("sig_relay_308_inplace", sig not in ("", "0")))
    disk = remote(ctx, "df -B1 --output=avail /root/autodl-tmp | tail -1").stdout.strip()
    events.append(("disk_avail_bytes", disk))
    for it in man["items"]:
        if it.get("readiness") != "READY":
            continue
        for pin in it.get("remote_pins", []):
            rpath = os.environ.get(pin["path_env"], "")
            if not rpath:
                fail(2, "%s 机上钉路径环境变量 %s 未设·0 预填路径" % (it["id"], pin["path_env"]))
            got = remote(ctx, "sha256sum " + shlex.quote(rpath)).stdout.split()
            if not got or got[0][:16] != pin["sha16"]:
                fail(2, "%s 机上钉漂移 %s 期望 %s" % (it["id"], rpath, pin["sha16"]))
    t_ready = epoch()
    led.add("S2 实锚/守护/钉核(点火前)", t_anchor, t_ready, "点火前准备(计入空转门)", "GPU 未实用段全程计空转〔A.36〕")

    # ④ 余量门（仅点火前规划面·一次）
    idle_elapsed = int((t_ready - (led.rows[0][1] if led.rows[0][1] else t_tcp)))
    ok, why = idle_gate(man, idle_elapsed)
    events.append(("idle_gate", why))
    if not ok:
        led.dump("余量门不达→0 点火·关机止损〔B.2〕：%s" % why)
        fail(3, "余量门不达·0 点火：%s" % why)

    # ⑤ 项间 0 空等·逐项点火→跑完为止→提取式拉回
    for it in man["items"]:
        if it.get("readiness") != "READY":
            events.append(("skip", "%s 就绪度 %s（%s）·0 点火" % (it["id"], it.get("readiness"), it.get("slot_pointer", ""))))
            continue
        cmd = "cd " + shlex.quote(it["remote_cwd"]) + " && " + " ".join(shlex.quote(c) for c in it["cmd"])
        t0 = epoch()
        r = subprocess.run(ctx["ssh_cmd"] + " " + shlex.quote(cmd), shell=True, capture_output=True, text=True)
        t1 = epoch()
        led.add("S3 %s 运行段" % it["id"], t0, t1, "GPU实用", "rc=%d·跑完为止 0 中途终止〔A.59〕" % r.returncode)
        rc_pull, err = pull(ctx, it["remote_out_glob"], os.path.join(out_dir, "pull_%s_%s" % (it["id"], win_no)))
        status = "DONE" if r.returncode == 0 else "BLOCKED(受阻存档亦拉回 rc_pull=%d)" % rc_pull
        events.append(("item", "%s status=%s rc=%d wall=%.0fs" % (it["id"], status, r.returncode, t1 - t0)))
        if rc_pull != 0:
            events.append(("pull_warn", err))

    # ⑥ 跑毕后预留段：末尾核＋关机〔B.2〕
    t_post = epoch()
    if not args.no_shutdown:
        remote(ctx, "bash /usr/bin/shutdown", check=False, timeout=30)
        time.sleep(20)
        refused = 0
        for _ in range(5):
            if not tcp_open(host, port):
                refused += 1
            time.sleep(5)
        events.append(("shutdown", "TCP refused ×%d/5" % refused))
    led.add("S4 跑毕→关机", t_post, epoch(), "跑毕后预留段(计入空转门)", "关机义务〔B.2〕" if not args.no_shutdown else "--no-shutdown·席侧另关")
    idle, useful, other = led.dump("空转硬门口径＝S0+S2+S4 ≤ %d s〔PI 11:20 帧·A.59〕" % man["idle_hard_gate_s"])
    summary = {"window": win_no, "idle_s": idle, "useful_s": useful, "other_s": other, "events": events}
    with open(os.path.join(out_dir, "chain_run_%s.json" % win_no), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, ensure_ascii=False, indent=1)
    print("链毕：空转 %d s／实用 %d s／其他 %d s" % (idle, useful, other))


def main():
    ap = argparse.ArgumentParser(description="机1 点火链包编排器（队310）")
    ap.add_argument("--dry-run", action="store_true", help="CPU 干跑：钉核＋预算规划·0 机面")
    ap.add_argument("--run", action="store_true", help="有卡执行（本地编排·机上实跑）")
    ap.add_argument("--out", required=True, help="出口目录（干跑件标非读数）")
    ap.add_argument("--ssh-cmd", default="", help="运行时 ssh 命令前缀（凭据 0 内嵌）")
    ap.add_argument("--scp-cmd", default="", help="运行时 scp 命令前缀（凭据 0 内嵌）")
    ap.add_argument("--remote-user-host", default="", help="scp 用 user@host（0 口令）")
    ap.add_argument("--tcp-host", default="")
    ap.add_argument("--tcp-port", default=int(os.environ.get("CHAIN_M1_PORT", "41995")))
    ap.add_argument("--no-shutdown", action="store_true")
    args = ap.parse_args()
    man = load_manifest()
    os.makedirs(args.out, exist_ok=True)
    if args.dry_run:
        bad = verify_local_pins(man)
        ready, slots, blocked, used = plan_summary(man)
        gate_ok = used <= man["idle_hard_gate_s"]
        plan = {"mode": "dry-run·非读数", "manifest": MANIFEST_NAME, "idle_hard_gate_s": man["idle_hard_gate_s"],
                "budget_plan_s": man["timeline_budget_s"], "budget_plan_total_s": used, "gate_ok_by_plan": gate_ok,
                "ready": [i["id"] for i in ready], "slot": [i["id"] for i in slots], "blocked": [i["id"] for i in blocked],
                "pin_mismatch": bad}
        with open(os.path.join(args.out, "chain_dryrun_plan_非读数.json"), "w", encoding="utf-8") as fh:
            json.dump(plan, fh, ensure_ascii=False, indent=1)
        print(json.dumps(plan, ensure_ascii=False))
        if bad:
            fail(2, "钉核不合 %d 处·拒跑" % len(bad))
        if not gate_ok:
            fail(3, "预案空转预算超硬门·拒点火")
        print("DRY-RUN OK rc=0")
        return 0
    if args.run:
        run_machine(man, args, args.out)
        return 0
    fail(2, "须指定 --dry-run 或 --run")


if __name__ == "__main__":
    sys.exit(main())
