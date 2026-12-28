sh
export PATH=/root/miniconda3/bin:$PATH
/root/miniconda3/bin/python3 -m pip install -q pytest 2>&1 | tail -2
/root/miniconda3/bin/python3 -c "import pytest;print('pytest_installed',pytest.__version__)"
cd /root/autodl-tmp/ign573_20261228 && /root/miniconda3/bin/python3 -m pytest -q mvpv1/tests 2>&1 | tail -6
echo "PYTEST_RC=$?"
echo PYTEST_DONE
