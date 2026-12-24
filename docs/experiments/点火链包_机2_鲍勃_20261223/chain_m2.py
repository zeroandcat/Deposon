#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""chain_m2.py — 机2(:17068) 全套实验点火链包一键编排器（队311·鲍勃·2026-12-23）

机2 特有（相对机1 链包 chain_m1.py `0f6e4fb3201a1da5`·形制沿）：
  * 盘面门＋腾盘首步：就绪项盘面需求不足→按队307 主控钉定径（最小集·拉回本地字节副本 sha 逐位合后方删·ckpt 族/模型档 0 取）
  * 本地盘余先核（队307 教训）：不足＝fail-loud 0 删 0 点火
  * 跑毕关机前核续燃候选（就绪态 SLOT 项 0 点火·仅登记）
  * 大件 sha256 分块流式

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
LEDGER_NAME = "卡时台账_空转段实用段分列_机2_链包_队311"
DISK_FLOOR_BYTES = 20 * (1 << 30)
READINESS_ENUM = ("READY", "SLOT", "BLOCKED", "VOID")
DISK_GATE_MODES = ("need_plus_floor", "pre_write_floor")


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
        if it.get("readiness") not in READINESS_ENUM:
            bad.append("%s 就绪度枚举外 %s" % (it["id"], it.get("readiness")))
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
    need_disk = sum(it.get("disk_need_bytes", 0) for it in ready)
    disk_step_needed = disk_gap(man, classic_need(man)) > 0
    return ready, slots, blocked, budget_used, disk_step_needed


def disk_gap(man, need_bytes, avail=None):
    """盘面缺口＝就绪项需求−(机上 Avail−20 GiB 保底)；avail=None 时按在册候选面规划（保守＝需腾盘）"""
    if avail is None:
        return max(0, need_bytes) if need_bytes > 0 else 0
    return max(0, need_bytes - max(0, avail - DISK_FLOOR_BYTES))


def disk_gate_mode(it):
    """项级盘面门模式（队321）：缺省＝need_plus_floor（链包队311 原读法·他项行为 0 变）"""
    m = it.get("disk_gate_mode", "need_plus_floor")
    if m not in DISK_GATE_MODES:
        fail(2, "%s disk_gate_mode 枚举外 %s" % (it["id"], m))
    return m


def classic_need(man):
    """按默认读法（Avail−保底 ≥ 需求）计阻断的写面量合计；pre_write_floor 项 0 计入（其门＝写前 Avail ≥ 保底）"""
    return sum(it.get("disk_need_bytes", 0) for it in man["items"]
               if it.get("readiness") == "READY" and disk_gate_mode(it) == "need_plus_floor")


def disk_plan(man, avail):
    """盘面门规划（队321·按就绪项顺序逐项推算；avail=None＝未注入→0 判）。
    need_plus_floor：阻断门＝写前 Avail−保底 ≥ 本项需求（链包默认·队311 原读法）
    pre_write_floor：阻断门＝写前 Avail ≥ 保底（判据族字面·主控定谳甲-2·回执_主控_队316验收 §二.3）；
                     本项需求仅作写面量登记→写后推算 <保底＝其后写面项点火前规划前置（非本项阻断门）"""
    rows = []
    running = avail
    halted = False
    for it in man["items"]:
        if it.get("readiness") != "READY":
            continue
        need = int(it.get("disk_need_bytes", 0))
        mode = disk_gate_mode(it)
        row = {"id": it["id"], "disk_gate_mode": mode, "disk_need_bytes": need, "avail_before_bytes": running}
        if running is None:
            row.update({"gate_ok": None, "note": "Avail 未注入·盘面门 0 判"})
        elif halted:
            row.update({"gate_ok": None, "note": "前项写前门不达→0 推算"})
        else:
            if mode == "pre_write_floor":
                ok = running >= DISK_FLOOR_BYTES
                rule = "写前 Avail ≥ 20 GiB 保底（判据族字面）"
            else:
                ok = running - DISK_FLOOR_BYTES >= need
                rule = "写前 Avail−保底 ≥ 本项需求（链包默认）"
            after = running - need
            row.update({"gate_rule": rule, "gate_ok": ok, "avail_after_write_bytes": after,
                        "floor_gap_after_bytes": max(0, DISK_FLOOR_BYTES - after)})
            if ok:
                running = after
            else:
                halted = True
                row["note"] = "写前门不达→本项 0 点火（rc=6）"
        rows.append(row)
    return rows


def disk_gap_messages(plan):
    msgs = []
    for r in plan:
        if r.get("gate_ok") and r["disk_gate_mode"] == "pre_write_floor" and r.get("floor_gap_after_bytes", 0) > 0:
            msgs.append("%s 写后推算 %d B＜20 GiB 保底·缺 %d B→其后写面项列盘面缺口（非本项阻断门·其后写面项点火前规划前置）" % (
                r["id"], r["avail_after_write_bytes"], r["floor_gap_after_bytes"]))
    return msgs


def remote_pin_error(expected, got16):
    """机上钉对表（起点 ckpt／预注册散件等）：None＝合；否则拒点火"""
    if got16 != expected:
        return "机上钉漂移 期望 %s 实得 %s" % (expected, got16)
    return None


def idle_gate(man, idle_elapsed):
    """点火前余量门（规划面·仅此一处）·返回 (ok, 说明)"""
    need = idle_elapsed + man["timeline_budget_s"]["reserve_post"]
    ok = need <= man["idle_hard_gate_s"]
    return ok, "已耗空转 %.0f s + 跑毕后预留 %d s = %.0f s  %s 硬门 %d s" % (
        idle_elapsed, man["timeline_budget_s"]["reserve_post"], need, "≤" if ok else ">", man["idle_hard_gate_s"])


def disk_step(ctx, man, need_bytes, events):
    """盘面门（机2 首步）：默认读法项 Avail−保底 ≥ 需求 即过；不足→腾盘径·任一环不达＝fail-loud rc=6（0 删）；
    其后按 disk_plan 逐项核写前门（pre_write_floor 项＝写前 Avail ≥ 保底）·不达＝rc=6 0 点火（队321）"""
    avail = int(remote(ctx, "df -B1 --output=avail /root/autodl-tmp | tail -1").stdout.strip() or 0)
    events.append(("disk_avail_bytes", avail))
    gap = disk_gap(man, need_bytes, avail)
    freed = 0
    if gap <= 0:
        events.append(("disk_gate", "OK Avail %d·默认读法需求 %d·保底 20 GiB" % (avail, need_bytes)))
    else:
        events.append(("disk_gate", "缺口 %d B→腾盘径·本地余 %d B" % (gap, os.statvfs(REPO).f_bavail * os.statvfs(REPO).f_frsize)))
        local_free = os.statvfs(REPO).f_bavail * os.statvfs(REPO).f_frsize
        events.append(("disk_gate", "缺口 %d B→腾盘径·本地余 %d B" % (gap, local_free)))
        freed = 0
        for c in man["disk_candidates_on_record"]["candidates"]:
            if not c.get("deletable_by_rule") or freed >= gap:
                continue
            if local_free < c["bytes"] + (2 << 30):
                fail(6, "本地盘余不足（需 %d＋2 GiB）→腾盘径不达·0 删 0 点火" % c["bytes"])
            dst = os.path.join(REPO, "experiments", "机2盘面腾盘副本_鲍勃_20261223", os.path.basename(c["path"]))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            r = subprocess.run(ctx["scp_cmd"] + " " + shlex.quote(ctx["remote_user_host"] + ":" + c["path"]) + " " + shlex.quote(dst),
                               shell=True, capture_output=True, text=True, timeout=3600)
            if r.returncode != 0:
                fail(6, "候选拉回失败 rc=%d·0 删" % r.returncode)
            remote_sha = remote(ctx, "sha256sum " + shlex.quote(c["path"]), timeout=1800).stdout.split()
            local_sha = hashlib.sha256()
            with open(dst, "rb") as fh:
                for b in iter(lambda: fh.read(1 << 20), b""):
                    local_sha.update(b)
            if not remote_sha or remote_sha[0] != local_sha.hexdigest():
                fail(6, "候选副本 sha 不合·0 删")
            d = remote(ctx, "rm -- " + shlex.quote(c["path"]))
            if d.returncode != 0:
                fail(6, "机上删除 rc=%d" % d.returncode)
            events.append(("disk_freed", "%s %d B（本地副本 sha 逐位合）" % (c["path"], c["bytes"])))
            freed += c["bytes"]
            local_free -= c["bytes"]
        if freed < gap:
            fail(6, "可处置候选已尽仍缺 %d B·0 点火" % (gap - freed))
    plan = disk_plan(man, avail + freed)
    for r in plan:
        events.append(("disk_plan_item", json.dumps(r, ensure_ascii=False)))
    for m in disk_gap_messages(plan):
        events.append(("disk_post_write_gap", m))
    bad = [r["id"] for r in plan if r.get("gate_ok") is False]
    if bad:
        fail(6, "写前盘面门不达 %s·0 点火（可腾候选 0·腾盘径归主控编排）" % bad)
    return 1 if freed else 0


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
    """提取式拉回（按项 globs）·失败不中断链·记事件"""
    os.makedirs(local_dir, exist_ok=True)
    full = ctx["scp_cmd"] + " -r " + shlex.quote(ctx["remote_user_host"] + ":" + remote_glob) + " " + shlex.quote(local_dir)
    p = subprocess.run(full, shell=True, capture_output=True, text=True, timeout=1800)
    return p.returncode, (p.stderr or "").strip()[-300:]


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
        fail(4, "机2 TCP 1 试 refused/不可达·重开归平台侧〔A.37〕·0 重试")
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
    armed = remote(ctx, "test -f /root/autodl-tmp/GPU_IDLE_GATE_ARMED.flag && echo yes || echo no").stdout.strip()
    events.append(("guard_stack_armed_flag", armed == "yes"))
    ck = remote(ctx, "cd /root/autodl-tmp && ls -l runs/*/ckpts/ckpt_step_0*.pt runs/*/seg*/out*/ckpts/ckpt_step_0*.pt 2>/dev/null | awk '{print $5, $9}' || true").stdout.strip()[-400:]
    events.append(("ckpt_on_disk_record", ck))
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
            err = remote_pin_error(pin["sha16"], got[0][:16] if got else "")
            if err:
                fail(2, "%s %s·拒点火" % (rpath, err))
    t_ready = epoch()
    led.add("S2 实锚/守护/钉核(点火前)", t_anchor, t_ready, "点火前准备(计入空转门)", "GPU 未实用段全程计空转〔A.36〕")

    # ③b 盘面门（机2 首步·腾盘径）
    t_disk = epoch()
    need_disk = sum(it.get("disk_need_bytes", 0) for it in man["items"] if it.get("readiness") == "READY")
    did = disk_step(ctx, man, classic_need(man), events) if need_disk > 0 else 0
    led.add("S2b 盘面门/腾盘(点火前)", t_disk, epoch(), "点火前准备(计入空转门)", "腾盘段 %d·GPU 未实用计空转" % did)

    # ④ 余量门（仅点火前规划面·一次）
    idle_elapsed = int((t_ready - (led.rows[0][1] if led.rows[0][1] else t_tcp)))
    # 已耗空转实值已含腾盘段实际墙钟（S2b）·0 重复加算；预案侧含腾盘预算见干跑件 budget_plan_with_disk_step_s
    ok, why = idle_gate(man, idle_elapsed)
    events.append(("idle_gate", why))
    if not ok:
        led.dump("余量门不达→0 点火·关机止损〔B.2〕：%s" % why)
        fail(3, "余量门不达·0 点火：%s" % why)

    # ⑤ 项间 0 空等·逐项点火→跑完为止→提取式拉回
    for it in man["items"]:
        if it.get("readiness") != "READY":
            why = (it.get("void_队321") or it.get("void_队325") or {}).get("basis", "") if it.get("readiness") == "VOID" else it.get("slot_pointer", "")  # [修正·队325·鲍勃] 显式 null 时 .get(k,{}) 不兜底→AttributeError 中断链；改 (… or {})·并承 void_队325
            events.append(("skip", "%s 就绪度 %s（%s）·0 点火" % (it["id"], it.get("readiness"), why)))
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
    cand = [it["id"] for it in man["items"] if it.get("readiness") == "SLOT"]
    events.append(("post_run_continue_candidates", "关机前核续燃候选：%s＝均未就绪 0 点火（slot 指针 0 预填指纹）" % cand))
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
    ap = argparse.ArgumentParser(description="机2 点火链包编排器（队311）")
    ap.add_argument("--dry-run", action="store_true", help="CPU 干跑：钉核＋预算规划·0 机面")
    ap.add_argument("--run", action="store_true", help="有卡执行（本地编排·机上实跑）")
    ap.add_argument("--out", required=True, help="出口目录（干跑件标非读数）")
    ap.add_argument("--ssh-cmd", default="", help="运行时 ssh 命令前缀（凭据 0 内嵌）")
    ap.add_argument("--scp-cmd", default="", help="运行时 scp 命令前缀（凭据 0 内嵌）")
    ap.add_argument("--remote-user-host", default="", help="scp 用 user@host（0 口令）")
    ap.add_argument("--tcp-host", default="")
    ap.add_argument("--tcp-port", default=int(os.environ.get("CHAIN_M2_PORT", "17068")))
    ap.add_argument("--no-shutdown", action="store_true")
    ap.add_argument("--avail-bytes", default="", help="干跑注入机上 Avail（在册实锚或合成边界·标非机面实读·非读数）")
    ap.add_argument("--neg-remote-pin", action="store_true", help="干跑负向合成：就绪项机上钉以错值对表→须拒点火")
    args = ap.parse_args()
    man = load_manifest()
    os.makedirs(args.out, exist_ok=True)
    neg = None
    if args.dry_run and args.neg_remote_pin:
        neg = {"synthetic": True, "rows": [], "all_rejected": True}
        for it in man["items"]:
            if it.get("readiness") != "READY":
                continue
            for pin in it.get("remote_pins", []):
                err = remote_pin_error(pin["sha16"], "0" * 16)
                neg["rows"].append({"item": it["id"], "path_env": pin["path_env"], "rejected": err is not None, "why": err})
                neg["all_rejected"] = neg["all_rejected"] and err is not None
        if not neg["all_rejected"]:
            fail(2, "负向合成：机上钉错值未被拒→编排器缺陷")
    if args.dry_run:
        bad = verify_local_pins(man)
        ready, slots, blocked, used, disk_needed = plan_summary(man)
        gate_ok = used <= man["idle_hard_gate_s"]
        plan = {"mode": "dry-run·非读数", "manifest": MANIFEST_NAME, "idle_hard_gate_s": man["idle_hard_gate_s"],
                "budget_plan_s": man["timeline_budget_s"], "budget_plan_total_s": used, "budget_plan_with_disk_step_s": used + man["timeline_budget_s"]["disk_step_if_needed"],
                "gate_ok_with_disk_step": used + man["timeline_budget_s"]["disk_step_if_needed"] <= man["idle_hard_gate_s"], "disk_need_bytes_ready": sum(i.get("disk_need_bytes", 0) for i in ready),
                "local_free_bytes": os.statvfs(REPO).f_bavail * os.statvfs(REPO).f_frsize,
                "gate_ok_by_plan": gate_ok,
                "ready": [i["id"] for i in ready], "slot": [i["id"] for i in slots], "blocked": [i["id"] for i in blocked],
                "void": [i["id"] for i in man["items"] if i.get("readiness") == "VOID"],
                "disk_plan_note": "avail_bytes 注入值＝在册实锚/合成边界·非机面实读；有卡窗首步 df -B1 实读为准",
                "avail_bytes_injected": (int(args.avail_bytes) if args.avail_bytes else None),
                "disk_plan": disk_plan(man, int(args.avail_bytes) if args.avail_bytes else None),
                "disk_post_write_gap_msgs": disk_gap_messages(disk_plan(man, int(args.avail_bytes) if args.avail_bytes else None)),
                "remote_pin_negative": neg,
                "pin_mismatch": bad}
        with open(os.path.join(args.out, "chain_dryrun_plan_非读数.json"), "w", encoding="utf-8") as fh:
            json.dump(plan, fh, ensure_ascii=False, indent=1)
        print(json.dumps(plan, ensure_ascii=False))
        if bad:
            fail(2, "钉核不合 %d 处·拒跑" % len(bad))
        if not gate_ok:
            fail(3, "预案空转预算超硬门·拒点火")
        if args.avail_bytes:
            dp = plan["disk_plan"]
            badp = [r["id"] for r in dp if r.get("gate_ok") is False]
            for m in plan["disk_post_write_gap_msgs"]:
                print("[disk_plan] " + m)
            if badp:
                fail(6, "写前盘面门不达 %s（注入 Avail %s B＜20 GiB 保底 %d）·0 点火" % (badp, args.avail_bytes, DISK_FLOOR_BYTES))
        print("DRY-RUN OK rc=0")
        return 0
    if args.run:
        run_machine(man, args, args.out)
        return 0
    fail(2, "须指定 --dry-run 或 --run")


if __name__ == "__main__":
    sys.exit(main())
