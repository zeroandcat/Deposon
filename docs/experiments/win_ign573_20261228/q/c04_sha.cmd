sh
cd /root/autodl-tmp/ign573_20261228 && find . -type f | sort | xargs sha256sum > /tmp/.m573_remote_sha.txt && cat /tmp/.m573_remote_sha.txt
echo SHA_DONE
