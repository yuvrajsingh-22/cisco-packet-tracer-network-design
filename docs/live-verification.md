# Reproduce the functional checks

Open [Multi-LAN-Enterprise-Network.pkt](../simulation/Multi-LAN-Enterprise-Network.pkt) in Cisco Packet Tracer 9.0.1 or compatible software. Use Realtime mode. I use the authentication material in this file only for my isolated lab. Do not reuse it on real systems.

1. R1 CLI (privileged EXEC): `show ip interface brief` and `show ipv6 interface brief`. All three routed interfaces should be up/up.
2. IT-PC1 Command Prompt: `ping 10.192.0.131` and `ping 2001:DB8:192:3::2`. Repeat an initial timeout; document both outcomes.
3. Guest-Phone Config > Wireless0: confirm Enterprise-Guest, WPA2-PSK/AES, DHCP enabled and a valid lease within 10.192.0.100 to 10.192.0.126. Settings should show gateway 10.192.0.1 and DNS 10.192.0.222.
4. DNS-SERVER > Services > DNS: confirm enterprise-ipv4.test (A) and enterprise-ipv6.test (AAAA).
5. IT-PC1 Web Browser: open `http://enterprise-ipv4.test`, `https://enterprise-ipv4.test` and `http://enterprise-ipv6.test` separately.
6. IT-PC1 Command Prompt: ping both hostnames. Confirm the resolved addresses and replies.
7. IT-PC2 Command Prompt: `ssh -l admin 10.192.0.1`, authenticate with local lab credentials, then `exit`. Repeat with `ssh -l admin 10.192.0.2`. Do not expose passwords, hashes or keys.

See my [observed results](test-results.md) for the tests I completed. I did not separately record guest lease renewal or test guest isolation.
