#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# m152_ssh.py —— 队152 机1 SSH 行使器（爱丽丝席）
# 凭据源＝handover/PI_帧存_20261220_0005_*.md（群史原帧唯一真源·帧存件承载）
# 解析在进程内存内完成·值 0 落盘 0 复述 0 回显·即用即弃（进程结束即散）
# MODE=probe 门核只读｜MODE=exec 执行 CMD｜MODE=put 上传 LOCAL->REMOTE（SFTP）
# MODE=get 下载 REMOTE->LOCAL｜MODE=putdir 递归上传目录
import sys, os, time, json, re
import paramiko

FRAME = '/home/z/my-project/handover/PI_帧存_20261220_0005_伪学主题与全资源开放与夜授权续授令帧.md'

def load_m1_creds():
    """从 0005 帧存件解析机1(:41995) SSH 凭据（内存内·0 落盘 0 回显）。"""
    with open(FRAME, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()
    for i, ln in enumerate(lines):
        if '41995' in ln and ln.strip().startswith('ssh'):
            # 凭据行＝紧随其后的下一非空行
            for j in range(i + 1, min(i + 4, len(lines))):
                s = lines[j].strip()
                if s and not s.startswith('ssh') and not s.startswith('#'):
                    return 'connect.nmb1.seetacloud.com', 41995, s
    raise RuntimeError('FRAME-CRED-ABSENT: 0005 帧存件机1 凭据解析空返（fail-loud·回捞空返即报）')

HOST, PORT, PW = load_m1_creds()
MODE = os.environ.get('M152_MODE', 'probe')
CMD = os.environ.get('M152_CMD', 'echo M152_OK')
TAG = os.environ.get('M152_TAG', 'm1')
LOCAL = os.environ.get('M152_LOCAL', '')
REMOTE = os.environ.get('M152_REMOTE', '')
DEADLINE = int(os.environ.get('M152_DEADLINE', '600'))

def connect():
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(HOST, port=PORT, username='root', password=PW,
                timeout=25, banner_timeout=25, auth_timeout=25,
                look_for_keys=False, allow_agent=False)
    return cli

def rrun(cli, cmdline, deadline):
    ch = cli.get_transport().open_session()
    ch.settimeout(30)
    ch.exec_command(cmdline)
    buf = []
    t0 = time.time()
    while True:
        got = False
        while ch.recv_ready():
            buf.append(ch.recv(65536).decode('utf-8', 'replace')); got = True
        while ch.recv_stderr_ready():
            buf.append('[stderr] ' + ch.recv_stderr(65536).decode('utf-8', 'replace')); got = True
        if ch.exit_status_ready() and not ch.recv_ready() and not ch.recv_stderr_ready():
            break
        if time.time() - t0 > deadline:
            buf.append('\n[LOCAL-TIMEOUT after %ss]' % deadline)
            ch.close()
            return ''.join(buf), 124
        if not got:
            time.sleep(0.4)
    rc = ch.recv_exit_status()
    ch.close()
    return ''.join(buf), rc

def main():
    out = {'tag': TAG, 'mode': MODE, 'host': HOST, 'port': PORT, 'attempts': []}
    cli = None
    for i in (1, 2):  # 有界两试＝终态确认·AUTHFAIL 面由 attempts err 呈现·0 自动重试第三轮
        t0 = time.time()
        try:
            cli = connect()
            out['attempts'].append({'n': i, 'ok': True, 'secs': round(time.time() - t0, 1)})
            break
        except Exception as e:
            out['attempts'].append({'n': i, 'ok': False,
                                    'err': type(e).__name__, 'secs': round(time.time() - t0, 1)})
            cli = None
            if i == 1:
                time.sleep(8)
    if cli is None:
        out['verdict'] = 'UNREACHABLE_OR_AUTHFAIL'
        print(json.dumps(out, ensure_ascii=False))
        sys.exit(2)
    try:
        if MODE == 'probe':
            text, rc = rrun(cli, CMD, DEADLINE)
            out.update({'verdict': 'REACHABLE', 'rc': rc, 'text': text})
        elif MODE == 'exec':
            text, rc = rrun(cli, CMD, DEADLINE)
            out.update({'verdict': 'EXEC_DONE', 'rc': rc, 'text': text})
        elif MODE in ('put', 'get', 'putdir'):
            sftp = cli.open_sftp()
            if MODE == 'put':
                sftp.put(LOCAL, REMOTE)
                st = sftp.stat(REMOTE)
                out.update({'verdict': 'PUT_OK', 'remote': REMOTE, 'size': st.st_size})
            elif MODE == 'get':
                sftp.get(REMOTE, LOCAL)
                out.update({'verdict': 'GET_OK', 'local': LOCAL,
                            'size': os.path.getsize(LOCAL)})
            elif MODE == 'putdir':
                n = 0
                for root, dirs, files in os.walk(LOCAL):
                    rel = os.path.relpath(root, LOCAL)
                    rdir = REMOTE if rel == '.' else posix_join(REMOTE, rel)
                    try:
                        sftp.stat(rdir)
                    except IOError:
                        sftp.mkdir(rdir)
                    for fn in files:
                        sftp.put(os.path.join(root, fn), posix_join(rdir, fn))
                        n += 1
                out.update({'verdict': 'PUTDIR_OK', 'files': n})
            sftp.close()
    finally:
        cli.close()
    print(json.dumps(out, ensure_ascii=False))

def posix_join(a, b):
    return a.rstrip('/') + '/' + b

if __name__ == '__main__':
    main()
