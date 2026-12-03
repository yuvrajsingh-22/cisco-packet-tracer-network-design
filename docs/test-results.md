# Functional verification

**Date:** December 3, 2026. **Environment:** Cisco Packet Tracer 9.0.1 (saved version 9.0.1.0858).

I performed the following live tests in Cisco Packet Tracer. I included screenshots of the relevant application windows and omitted the wireless passphrase from the published evidence. I identify tests for which I did not capture separate screenshots.

| Test | Method | Result | Evidence |
|---|---|---|---|
| Topology | Logical workspace | Three routed LANs; green wired link indicators | [01](../screenshots/01-network-topology.png) |
| IPv4 interfaces | `show ip interface brief` | G0/0, G0/1, G0/2 up/up | [02](../screenshots/02-router-ipv4.png) |
| IPv6 interfaces | `show ipv6 interface brief` | Three routed interfaces up/up, global addresses and FE80::1 | [03](../screenshots/03-router-ipv6.png) |
| IPv4 inter-LAN | IT-PC1: `ping 10.192.0.131` | First run 3/4 (25% loss); repeat 4/4 (0% loss) | [04](../screenshots/04-ipv4-routing.png) |
| IPv6 inter-LAN | IT-PC1: `ping 2001:DB8:192:3::2` | 4/4, 0% loss | [05](../screenshots/05-ipv6-routing.png) |
| Wireless and DHCP | Guest-Phone Wireless0 | Enterprise-Guest, WPA2-PSK/AES, 10.192.0.100/25 using DHCP | [06](../screenshots/06-wireless-dhcp.png) |
| DHCP options | Guest-Phone Settings (before SSID rename) | Gateway 10.192.0.1 and DNS 10.192.0.222 | [07](../screenshots/07-dhcp-gateway-dns.png) |
| DNS service | DNS server resource records | A and AAAA records point to web server | [08](../screenshots/08-dns-records.png) |
| HTTP over IPv4 | `http://enterprise-ipv4.test` | Custom portal rendered | [09](../screenshots/09-http-portal.png), [10](../screenshots/10-portal-footer.png) |
| HTTPS over IPv4 | `https://enterprise-ipv4.test` | Successful in my test, no screenshot | My test observation |
| HTTP over IPv6 | `http://enterprise-ipv6.test` | Successful in my test, no screenshot | My test observation |
| DNS resolution IPv4 | `ping enterprise-ipv4.test` | Resolves to 10.192.0.221; 4/4 replies | [11](../screenshots/11-dns-resolution.png) |
| DNS resolution IPv6 | `ping enterprise-ipv6.test` | Resolves to 2001:DB8:192:3::2; 4/4 replies | [11](../screenshots/11-dns-resolution.png) |
| SSH to router | IT-PC2: `ssh -l admin 10.192.0.1` | Authenticated R1 prompt | [12](../screenshots/12-ssh-access.png) |
| SSH to IT switch | IT-PC2: `ssh -l admin 10.192.0.2` | First authentication rejected, subsequent login successful | [12](../screenshots/12-ssh-access.png) |

## Troubleshooting observations

- My initial IPv4 ping timed out once. I repeated the test and received all four replies with zero packet loss. ARP resolution is a plausible explanation, but I did not trace the cause in Simulation mode.
- My initial SSH attempt from IT-PC1 did not reach the authenticated prompt. I checked R1's SSH v2 and VTY local authentication settings, then retried from IT-PC2 and successfully logged in without changing the router configuration. I did not establish the original client-side cause.
- I encountered a rejected password attempt on the IT switch before successfully authenticating on the next attempt. This demonstrates a successful authenticated session, not a comprehensive security assessment.
- I observed an in-range DHCP address on the wireless client. I did not separately record a forced lease renewal or an end-to-end guest traffic test.

## Saved-file cross-check

I used AI-assisted offline inspection to cross-check my final simulation against the saved configuration, using the documented modern Packet Tracer container format with authentication tag verification and decompressed length validation. The final file includes Enterprise-Guest on the AP and smartphone, the two updated DNS records and the custom portal HTML. All four devices' saved configuration LINE sequences match my original submission. I included my tested simulation unchanged in the private-ready package, with credentials that I use exclusively for this lab. The offline inspection did not involve running the simulator again.
