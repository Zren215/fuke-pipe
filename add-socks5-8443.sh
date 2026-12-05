#!/bin/bash
# Add a second SOCKS5 inbound on port 8443 (same user/pass as the 38745 one)
# to the WePC Indonesia box, in case the front proxy's egress blocks the
# high port 38745. Existing inbounds stay untouched.
set -e
CFG=/usr/local/etc/sing-box/config.json
[ -f "$CFG" ] || CFG=/etc/sing-box/config.json
LINK=$(cat /root/socks5.txt)
PW=$(echo "$LINK" | sed -E 's#socks5://idlink:([^@]*)@.*#\1#')
echo "PW_LEN=${#PW}"
cp "$CFG" "$CFG.bak.$(date +%s)"
python3 - "$CFG" "$PW" <<'EOF'
import json, sys
p, pw = sys.argv[1], sys.argv[2]
c = json.load(open(p))
ib = {"type": "socks", "tag": "socks-in-8443", "listen": "::", "listen_port": 8443,
      "users": [{"username": "idlink", "password": pw}]}
c['inbounds'] = [i for i in c.get('inbounds', []) if i.get('tag') != 'socks-in-8443'] + [ib]
json.dump(c, open(p, 'w'), indent=2)
print('ADDED 8443')
EOF
sing-box check -c "$CFG"
systemctl restart sing-box
sleep 2
systemctl is-active sing-box
ss -tlnp | grep -E '38745|8443' || true
echo "=== TEST 8443 ==="
curl -s -m 15 -x socks5h://idlink:$PW@127.0.0.1:8443 https://api.ipify.org || echo "8443 test failed"
echo
echo "=== DONE ==="
