# Reproduce the functional checks

Open [Multi-LAN-Enterprise-Network.pkt](../simulation/Multi-LAN-Enterprise-Network.pkt) in Cisco Packet Tracer 9.0.1 or compatible software. Use Realtime mode. I use the authentication material in this file only for my isolated lab. Do not reuse it on real systems.

1. R1 CLI (privileged EXEC): `show ip interface brief`, `show ipv6 interface brief`, `show ip route` and `show ipv6 route`. Verify all three routed interfaces and directly connected networks.
2. R1 CLI: `show running-config | section interface GigabitEthernet0/0`. Verify the helper address `10.192.0.220`.
3. DHCP-SERVER > Services > DHCP: verify `serverPool`, start `10.192.0.100`, mask `255.255.255.128`, 27 users, gateway `10.192.0.1` and DNS `10.192.0.222`.
4. IT-PC1 Command Prompt: `ping 10.192.0.131` and `ping 2001:DB8:192:3::2`. Repeat an initial timeout; document both outcomes.
5. HR-PC1 Command Prompt: `ping 10.192.0.221` and `ping 2001:DB8:192:3::2`.
6. IT-PC1 Command Prompt: `tracert 10.192.0.131` and `tracert 10.192.0.221`. Expect R1 (`10.192.0.1`) as first hop and the destination as second hop.
7. Guest-Phone Config > Wireless0: confirm Enterprise-Guest, WPA2-PSK/AES, DHCP enabled and a valid lease within `10.192.0.100` to `10.192.0.126`. Settings should show gateway `10.192.0.1` and DNS `10.192.0.222`.
8. DNS-SERVER > Services > DNS: confirm `enterprise-ipv4.test` (A) and `enterprise-ipv6.test` (AAAA).
9. IT-PC1 Web Browser: open `http://enterprise-ipv4.test`, `https://enterprise-ipv4.test`, `http://enterprise-ipv6.test` and `https://enterprise-ipv6.test` separately.
10. IT-PC1 Command Prompt: ping both hostnames. Confirm the resolved addresses and replies.
11. Guest-Phone Web Browser: open `http://enterprise-ipv4.test`. Then use Command Prompt to run `ipconfig /release`, `ipconfig /renew` and `ipconfig /all`. Verify an in-range lease, subnet mask, gateway, DNS and DHCP server. The lease can differ from my observed address.
12. IT-SW, HR-SW and SERVER-SW CLI (privileged EXEC): `show mac address-table`. Generate traffic from endpoints if entries have aged out. Observe dynamically learned MAC addresses and associated ports.
13. IT-PC1 and HR-PC1 > Desktop > IP Configuration: compare static IPv4 and IPv6 settings with the [addressing plan](addressing-plan.md).
14. R1 CLI: `show ip ssh` and `show running-config | section line vty`. Verify SSH v2, local authentication and SSH-only transport. Do not expose passwords, hashes or keys.
15. IT-PC2 Command Prompt: `ssh -l admin 10.192.0.1`, authenticate with local lab credentials, then `exit`. Repeat with `ssh -l admin 10.192.0.2`.

See my [observed results](test-results.md) and [screenshot index](../screenshots/README.md). These checks demonstrate simulated functionality, not production security or guest isolation. I did not test SSH login on HR-SW or SERVER-SW.
