#!/bin/bash
# Add a SOCKS5 inbound (port 38745, user idlink) to the existing sing-box
# config on the WePC Indonesia box, keeping the 443 VLESS inbound untouched.
set -e
CFG=""
for p in /etc/sing-box/config.json /usr/local/etc/sing-box/config.json; do
  [ -f "$p" ] && CFG="$p" && break
done
[ -z "$CFG" ] && { echo "CONFIG NOT FOUND"; exit 1; }
echo "CFG=$CFG"
cp "$CFG" "$CFG.bak.$(date +%s)"
python3 - "$CFG" <<'EOF'
import json, sys, secrets, string
p = sys.argv[1]
c = json.load(open(p))
pw = ''.join(secrets.choice(string.ascii_letters + string.digits) for _ in range(16))
ib = {"type": "socks", "tag": "socks-in", "listen": "::", "listen_port": 38745,
      "users": [{"username": "idlink", "password": pw}]}
c['inbounds'] = [i for i in c.get('inbounds', []) if i.get('tag') != 'socks-in'] + [ib]
json.dump(c, open(p, 'w'), indent=2)
open('/root/socks5.txt', 'w').write('socks5://idlink:%s@202.155.139.37:38745' % pw)
EOF
sing-box check -c "$CFG"
systemctl restart sing-box
sleep 2
systemctl is-active sing-box
ss -tlnp | grep 38745 || true
echo "=== YOUR SOCKS5 LINK ==="
cat /root/socks5.txt
echo
PW=$(grep -o 'idlink:[^@]*' /root/socks5.txt | cut -d: -f2)
echo "EXIT IP TEST:"
curl -s -m 15 -x socks5h://idlink:$PW@127.0.0.1:38745 https://api.ipify.org || echo "curl test failed"
echo
echo "=== DONE ==="
