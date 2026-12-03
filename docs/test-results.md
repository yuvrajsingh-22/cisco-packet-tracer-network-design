# Functional verification

**Date:** December 3, 2026. **Environment:** Cisco Packet Tracer 9.0.1 (saved version 9.0.1.0858).

I performed the following live tests in Cisco Packet Tracer. I captured evidence during the original and expanded testing sessions. I included cropped screenshots of the relevant application windows and omitted wireless passphrases and device password hashes. The saved simulation predates the expanded testing session; runtime lease and MAC-table state can change when the simulation is opened.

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
| HTTPS over IPv4 | `https://enterprise-ipv4.test` | Portal rendered | [13](../screenshots/13-https-ipv4.png) |
| HTTP over IPv6 | `http://enterprise-ipv6.test` | Portal rendered | [14](../screenshots/14-http-ipv6.png) |
| HTTPS over IPv6 | `https://enterprise-ipv6.test` | Portal rendered | [15](../screenshots/15-https-ipv6.png) |
| DNS resolution IPv4 | `ping enterprise-ipv4.test` | Resolves to 10.192.0.221; 4/4 replies | [11](../screenshots/11-dns-resolution.png) |
| DNS resolution IPv6 | `ping enterprise-ipv6.test` | Resolves to 2001:DB8:192:3::2; 4/4 replies | [11](../screenshots/11-dns-resolution.png) |
| SSH to router | IT-PC2: `ssh -l admin 10.192.0.1` | Authenticated R1 prompt | [12](../screenshots/12-ssh-access.png) |
| SSH to IT switch | IT-PC2: `ssh -l admin 10.192.0.2` | First authentication rejected, subsequent login successful | [12](../screenshots/12-ssh-access.png) |
| DHCP pool | DHCP-SERVER Services > DHCP | `serverPool` active; .100 through .126; /25; gateway .1 and DNS .222 | [16](../screenshots/16-dhcp-server-pool.png) |
| DHCP relay | R1 `show running-config \| section interface GigabitEthernet0/0` | `ip helper-address 10.192.0.220` | [17](../screenshots/17-dhcp-relay.png) |
| IPv4 routes | R1 `show ip route` | Three connected subnets, three local /32 routes | [18](../screenshots/18-ipv4-routing-table.png) |
| IPv6 routes | R1 `show ipv6 route` | Three connected /64 prefixes, three local /128 routes, multicast entry | [19](../screenshots/19-ipv6-routing-table.png) |
| Wireless guest traffic | Guest-Phone: `http://enterprise-ipv4.test` | Portal rendered using hostname | [20](../screenshots/20-wireless-guest-web-access.png) |
| HR to Server Farm | HR-PC1: `ping 10.192.0.221`, `ping 2001:DB8:192:3::2` | 4/4 replies each; 0% loss | [21](../screenshots/21-hr-server-connectivity.png) |
| DHCP release/renew | Guest-Phone: `ipconfig /release`, `ipconfig /renew`, `ipconfig /all` | Address cleared to 0.0.0.0, renewed to 10.192.0.101/25; DHCP server 10.192.0.220, gateway and DNS correct | [22](../screenshots/22-dhcp-release-renew.png) |
| Traceroute | IT-PC1: `tracert 10.192.0.131`, `tracert 10.192.0.221` | Both traces completed in two hops, first hop 10.192.0.1 | [23](../screenshots/23-traceroute.png) |
| IT-SW MAC learning | `show mac address-table` | Three dynamic VLAN 1 entries on Fa0/1, Fa0/3 and Gi0/1 | [24](../screenshots/24-it-switch-mac-table.png) |
| HR-SW MAC learning | `show mac address-table` | Two dynamic VLAN 1 entries on Fa0/1 and Gi0/1 | [25](../screenshots/25-hr-switch-mac-table.png) |
| SERVER-SW MAC learning | `show mac address-table` | Two dynamic VLAN 1 entries on Fa0/1 and Gi0/1 | [26](../screenshots/26-server-switch-mac-table.png) |
| IT-PC1 static addressing | Desktop > IP Configuration | IPv4 and IPv6 static settings match addressing plan | [27](../screenshots/27-it-pc-static-addressing.png) |
| HR-PC1 static addressing | Desktop > IP Configuration | IPv4 and IPv6 static settings match addressing plan | [28](../screenshots/28-hr-pc-static-addressing.png) |
| R1 SSH configuration | `show ip ssh`, VTY and username configuration | SSH v2, local authentication, SSH-only transport on VTY 0–15, local admin user; secret values redacted | [29](../screenshots/29-ssh-configuration.png) |

I verified web access through the A- and AAAA-record hostnames and separately verified DNS resolution and dual-stack pings. I did not capture protocol-level packets or validate TLS certificates. The dynamic MAC tables reflect traffic present at the moment of each test; they do not necessarily list every connected endpoint.

## Troubleshooting observations

- My initial IPv4 ping timed out once. I repeated the test and received all four replies with zero packet loss. ARP resolution is a plausible explanation, but I did not trace the cause in Simulation mode.
- My initial SSH attempt from IT-PC1 did not reach the authenticated prompt. I checked R1's SSH v2 and VTY local authentication settings, then retried from IT-PC2 and successfully logged in without changing the router configuration. I did not establish the original client-side cause.
- I encountered a rejected password attempt on the IT switch before successfully authenticating on the next attempt. This demonstrates a successful authenticated session, not a comprehensive security assessment.
- I initially observed an in-range DHCP lease of `10.192.0.100`. In the expanded session I verified wireless portal access, released the lease, and obtained `10.192.0.101` from the documented DHCP server.
- The Packet Tracer CLI rejected `show running-config interface GigabitEthernet0/0`. I used `show running-config | section interface GigabitEthernet0/0` instead and verified the helper address without changing the configuration.

## Saved-file cross-check

I used AI-assisted offline inspection to cross-check my final simulation against the saved configuration, using the documented modern Packet Tracer container format with authentication tag verification and decompressed length validation. The final file includes Enterprise-Guest on the AP and smartphone, the two updated DNS records and the custom portal HTML. All four devices' saved configuration LINE sequences match my original submission. I included my tested simulation unchanged in the private-ready package, with credentials that I use exclusively for this lab. The offline inspection did not involve running the simulator again. I retained the previously saved simulation unchanged for this evidence update; the later screenshots document runtime observations rather than a new saved binary.
