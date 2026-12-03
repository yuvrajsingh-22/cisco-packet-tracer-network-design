#!/usr/bin/env python3
"""Static audit of the exported addressing plan. Does not simulate network traffic."""
import ipaddress as ip
import json
from pathlib import Path
from itertools import combinations

d = json.loads((Path(__file__).resolve().parents[1] / 'data/network-plan.json').read_text())
lan = {x['name']: x for x in d['lans']}
nets = {k: ip.ip_network(v['network']) for k, v in lan.items()}
v6 = {k: ip.ip_network(v['ipv6_prefix']) for k, v in lan.items()}
checks = []
def check(label, condition):
    checks.append((label, bool(condition)))

check('Three nonoverlapping IPv4 LANs within 10.192.0.0/24', len(nets)==3 and all(n.subnet_of(ip.ip_network('10.192.0.0/24')) for n in nets.values()) and all(not a.overlaps(b) for a,b in combinations(nets.values(),2)))
check('Three nonoverlapping IPv6 /64 prefixes', len(v6)==3 and all(n.prefixlen==64 for n in v6.values()) and all(not a.overlaps(b) for a,b in combinations(v6.values(),2)))
used = []
for name, x in lan.items():
    net = nets[name]
    gw, sw = ip.ip_address(x['gateway']), ip.ip_address(x['switch_ipv4'])
    check(f'{name}: router and switch use valid distinct host addresses', gw in net and sw in net and gw != sw and gw not in (net.network_address,net.broadcast_address) and sw not in (net.network_address,net.broadcast_address))
    used += [gw,sw]
for e in d['endpoints']:
    n=e['lan']; a=ip.ip_interface(e['ipv4']); b=ip.ip_interface(e['ipv6'])
    check(f"{e['name']}: IPv4 prefix, host, IPv6 prefix and gateway align", a.network==nets[n] and a.ip not in (nets[n].network_address,nets[n].broadcast_address) and b.network==v6[n] and e['gateway']==lan[n]['gateway'] and e['gateway_ipv6'].lower()=='fe80::1')
    used.append(a.ip)
check('No duplicate static IPv4 addresses among documented endpoints and infrastructure', len(used)==len(set(used)))
p=d['dhcp']; lo,hi=ip.ip_address(p['start']),ip.ip_address(p['end']); net=nets['IT']
check('DHCP pool fits IT subnet and avoids all documented static addresses', lo in net and hi in net and lo<=hi and lo!=net.network_address and hi!=net.broadcast_address and int(hi)-int(lo)+1==p['max_users'] and all(not lo<=a<=hi for a in used))
check('Saved and observed renewed guest DHCP leases fall within pool', all(lo<=ip.ip_address(p[k])<=hi for k in ('saved_guest_lease','observed_renewed_guest_lease')))
by_name={e['name']:e for e in d['endpoints']}
check('DHCP relay targets the documented DHCP server', p['relay']==str(ip.ip_interface(by_name['DHCP-SERVER']['ipv4']).ip))
check('DHCP gateway and DNS point to documented infrastructure', p['gateway']==lan['IT']['gateway'] and p['dns']==str(ip.ip_interface(by_name['DNS-SERVER']['ipv4']).ip))
http=by_name['HTTP-SERVER']; expected={'A':ip.ip_interface(http['ipv4']).ip,'AAAA':ip.ip_interface(http['ipv6']).ip}
check('DNS A and AAAA records match web server addresses', len(d['dns'])==2 and all(r['type'] in expected and ip.ip_address(r['address'])==expected[r['type']] for r in d['dns']))
check('Three router-to-switch connections and eight downstream wired links', len(d['wired_links'])==11 and sum(l['device_a']=='R1' for l in d['wired_links'])==3)
for label,ok in checks: print(f"{'PASS' if ok else 'FAIL'} | {label}")
print(f"\n{sum(ok for _,ok in checks)}/{len(checks)} static checks passed.")
print('Scope: exported plan consistency only. See docs/test-results.md for separate live evidence.')
raise SystemExit(0 if all(ok for _,ok in checks) else 1)
