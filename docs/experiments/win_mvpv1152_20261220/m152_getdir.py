#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# m152_getdir.py —— 机1 readings/pt 域全量回拉（SFTP 递归 get·爱丽丝席）
import os
import sys
import json
import stat as st_mod
import paramiko

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m152_wmount import load_m1_creds

WIN = os.path.dirname(os.path.abspath(__file__))


def pull(sftp, rdir, ldir, counter):
    for entry in sftp.listdir_attr(rdir):
        rp = rdir.rstrip('/') + '/' + entry.filename
        lp = os.path.join(ldir, entry.filename)
        if st_mod.S_ISDIR(entry.st_mode):
            os.makedirs(lp, exist_ok=True)
            pull(sftp, rp, lp, counter)
        else:
            sftp.get(rp, lp)
            counter['n'] += 1
            counter['bytes'] += entry.st_size


def main():
    host, port, pw = load_m1_creds()
    cli = paramiko.SSHClient()
    cli.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    cli.connect(host, port=port, username='root', password=pw, timeout=25,
                banner_timeout=25, auth_timeout=25, look_for_keys=False, allow_agent=False)
    sftp = cli.open_sftp()
    out = {}
    for tag, rdir, ldir in (
            ('readings', '/root/autodl-tmp/work_cell152/readings',
             os.path.join(WIN, 'machine_readings')),
            ('pt', '/root/autodl-tmp/work_cell152/pt',
             os.path.join(WIN, 'machine_pt')),
            ('a55_latest', '/root/autodl-tmp/work_cell150/latest_pt',
             os.path.join(WIN, 'machine_a55_latest')),
            ('a55_best', '/root/autodl-tmp/work_cell150/a55_best_pt',
             os.path.join(WIN, 'machine_a55_best'))):
        os.makedirs(ldir, exist_ok=True)
        c = {'n': 0, 'bytes': 0}
        pull(sftp, rdir, ldir, c)
        out[tag] = c
    sftp.close()
    cli.close()
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
