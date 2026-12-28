sh
cd /root/autodl-tmp/ign573_20261228 && /root/miniconda3/bin/python3 -m pytest -q mvpv1/tests > /tmp/.m573_pytest_full.txt 2>&1; echo "PYTEST_TRUE_RC=$?"; tail -4 /tmp/.m573_pytest_full.txt
echo RC_DONE
