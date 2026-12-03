# Addressing plan

## IPv4 network allocation

| Network | CIDR | Subnet mask | Broadcast | Router address | Switch management |
|---|---|---|---|---|---|
| IT | `10.192.0.0/25` | `255.255.255.128` | `10.192.0.127` | `10.192.0.1` | `IT-SW` `10.192.0.2` |
| HR | `10.192.0.128/26` | `255.255.255.192` | `10.192.0.191` | `10.192.0.129` | `HR-SW` `10.192.0.130` |
| Server Farm | `10.192.0.192/27` | `255.255.255.224` | `10.192.0.223` | `10.192.0.193` | `SERVER-SW` `10.192.0.194` |

I left the remaining `10.192.0.224/27` available for future use.

## IPv4 and IPv6 endpoints

| Device | IPv4 address | IPv6 address | IPv4 gateway |
|---|---|---|---|
| `IT-PC1` | `10.192.0.3/25` | `2001:DB8:192:1::2/64` | `10.192.0.1` |
| `IT-PC2` | `10.192.0.4/25` | `2001:DB8:192:1::3/64` | `10.192.0.1` |
| `HR-PC1` | `10.192.0.131/26` | `2001:DB8:192:2::2/64` | `10.192.0.129` |
| `HR-PC2` | `10.192.0.132/26` | `2001:DB8:192:2::3/64` | `10.192.0.129` |
| `HTTP-SERVER` | `10.192.0.221/27` | `2001:DB8:192:3::2/64` | `10.192.0.193` |
| `DNS-SERVER` | `10.192.0.222/27` | `2001:DB8:192:3::3/64` | `10.192.0.193` |
| `DHCP-SERVER` | `10.192.0.220/27` | `2001:DB8:192:3::4/64` | `10.192.0.193` |
| `Guest-Phone` | DHCP, observed `10.192.0.100/25` initially and `10.192.0.101/25` after renewal | `2001:DB8:192:1:201:43FF:FE04:1C6E/64` (observed) | `10.192.0.1` |

## Router interfaces

| Interface | IPv4 | IPv6 | Network |
|---|---|---|---|
| `R1 G0/0` | `10.192.0.1/25` | `2001:DB8:192:1::1/64` | IT |
| `R1 G0/1` | `10.192.0.129/26` | `2001:DB8:192:2::1/64` | HR |
| `R1 G0/2` | `10.192.0.193/27` | `2001:DB8:192:3::1/64` | Server Farm |

I configured `ip helper-address 10.192.0.220` on the IT router interface to relay DHCP requests.

## DHCP and DNS

- DHCP server: `10.192.0.220`; pool `serverPool`, network: `10.192.0.0/25`, starting at `10.192.0.100`, up to 27 addresses; default gateway `10.192.0.1`; DNS server `10.192.0.222`.
- Guest wireless SSID: `Enterprise-Guest`. I omit Wi-Fi keys from public screenshots and exported configuration excerpts.
- DNS A record: `enterprise-ipv4.test` -> `10.192.0.221`.
- DNS AAAA record: `enterprise-ipv6.test` -> `2001:DB8:192:3::2`.
- I assigned static IPv4 and IPv6 addresses to the four wired PCs. I verified representative IT-PC1 and HR-PC1 settings in the expanded testing session.

**Evidence:** I checked the saved configuration against my Packet Tracer screenshots from December 3, 2026. I observed the guest DHCP address `10.192.0.100` in the original saved simulation and `10.192.0.101` after a forced release and renewal in the expanded session. The pool spans `10.192.0.100` through `10.192.0.126`. These are dynamic leases, not permanent assignments. See [pool](../screenshots/16-dhcp-server-pool.png), [relay](../screenshots/17-dhcp-relay.png) and [renewal](../screenshots/22-dhcp-release-renew.png). I used `FE80::1` as the IPv6 default gateway for the documented wired endpoints. See my [test results](test-results.md).
