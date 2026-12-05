#!/bin/bash
# Reset the SOCKS5 password on the WePC box to a known value (both 38745 and
# 8443 inbounds), because the generated password was transcribed from a
# screenshot and one look-alike character (I/l/1) may have been misread.
set -e
CFG=/usr/local/etc/sing-box/config.json
[ -f "$CFG" ] || CFG=/etc/sing-box/config.json
NEWPW='Kd8xQ2mP9vR4'
cp "$CFG" "$CFG.bak.$(date +%s)"
python3 - "$CFG" "$NEWPW" <<'EOF'
import json, sys
p, pw = sys.argv[1], sys.argv[2]
c = json.load(open(p))
for ib in c['inbounds']:
    if ib.get('type') == 'socks':
        ib['users'] = [{"username": "idlink", "password": pw}]
json.dump(c, open(p, 'w'), indent=2)
open('/root/socks5.txt', 'w').write('socks5://idlink:%s@202.155.139.37:38745' % pw)
print('PW SET')
EOF
sing-box check -c "$CFG"
systemctl restart sing-box
sleep 2
systemctl is-active sing-box
echo "=== TEST 38745 ==="
curl -s -m 15 -x socks5h://idlink:$NEWPW@127.0.0.1:38745 https://api.ipify.org || echo "fail38745"
echo
echo "=== TEST 8443 ==="
curl -s -m 15 -x socks5h://idlink:$NEWPW@127.0.0.1:8443 https://api.ipify.org || echo "fail8443"
echo
echo "=== DONE ==="
