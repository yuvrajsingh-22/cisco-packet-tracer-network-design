# Multi-LAN Enterprise Network Design

**Cisco Packet Tracer | IPv4 VLSM | IPv6 | DHCP relay | DNS | HTTP/HTTPS | SSH**

I designed and implemented this simulated small-enterprise network to connect IT, HR and centralized infrastructure services. I originally developed it for CIS 192 at the University of the Fraser Valley and refined it into a networking portfolio project to demonstrate my practical networking, configuration and troubleshooting skills.

![Logical network topology](assets/network-topology.png)

## Project overview

| Component | Implementation |
|---|---|
| Network architecture | Cisco 2911 router, three Cisco 2960-24TT switches, three physically routed LANs |
| End devices | Four wired PCs, three servers, wireless access point and guest smartphone |
| Addressing | IPv4 VLSM and three IPv6 /64 networks |
| Infrastructure services | DHCP relay, DNS A/AAAA records, HTTP and HTTPS |
| Wireless | Enterprise-Guest SSID, WPA2-PSK with AES |
| Remote administration | SSH authentication on R1 and IT-SW |
| Validation | Live Packet Tracer tests and 19 static addressing-plan checks |

## Network design

| LAN | IPv4 subnet | Usable hosts | IPv4 gateway | IPv6 prefix |
|---|---|---:|---|---|
| IT | `10.192.0.0/25` | 126 | `10.192.0.1` | `2001:DB8:192:1::/64` |
| HR | `10.192.0.128/26` | 62 | `10.192.0.129` | `2001:DB8:192:2::/64` |
| Server Farm | `10.192.0.192/27` | 30 | `10.192.0.193` | `2001:DB8:192:3::/64` |

I used VLSM to allocate different subnet sizes within `10.192.0.0/24`, leaving `10.192.0.224/27` available for future expansion. I assigned static IPv4 and IPv6 addresses to the wired PCs and configured the wireless guest to obtain IPv4 settings from a centralized DHCP server through a router relay, along with automatic IPv6 configuration. I also configured DNS records using dedicated `.test` names for both web-server addresses.

[Full addressing plan](docs/addressing-plan.md) | [Cabling map](data/cabling.csv) | [Device configurations](configs/README.md)

## Implementation and testing

I tested the network in Cisco Packet Tracer on December 3, 2026. I checked interface status, inter-LAN connectivity, addressing, DNS, web services and remote device access.

| Test | Observed result |
|---|---|
| Router interfaces | All three IPv4 and IPv6 interfaces up/up |
| IT to HR, IPv4 | 4/4 replies, 0% loss on repeat test |
| IT to Server Farm, IPv6 | 4/4 replies, 0% loss |
| Wireless guest | Enterprise-Guest; original DHCP address `10.192.0.100/25`; renewed address `10.192.0.101/25`; portal loaded |
| DHCP relay and renewal | Verified pool, helper address, release and fresh lease |
| Routing tables | Three directly connected IPv4 subnets and three IPv6 prefixes |
| HR to Server Farm | IPv4 and IPv6 pings: 4/4 replies each, 0% loss |
| Traceroute | IT to HR and Server Farm: both paths reached the destination through R1 |
| Layer 2 switching | Dynamic MAC entries observed on all three switches |
| Static endpoint addressing | IT-PC1 and HR-PC1 IPv4/IPv6 settings verified |
| DNS A and AAAA queries | Both names resolved; 4/4 replies for each ping |
| HTTP over IPv4 | Custom portal loaded using DNS name |
| HTTPS over IPv4, HTTP and HTTPS over IPv6 | Custom portal loaded using each hostname; screenshots captured |
| SSH | R1 SSH v2 and SSH-only VTY settings verified; successful authenticated sessions on R1 and IT-SW |

### Actual Packet Tracer topology

![Packet Tracer logical workspace](screenshots/01-network-topology.png)

### IPv4 and IPv6 connectivity

![IPv4 and IPv6 ping results](screenshots/05-ipv6-routing.png)

### Enterprise Network Portal

I hosted a customized internal portal on the simulated web server at `10.192.0.221` and `2001:DB8:192:3::2`.

![Enterprise portal accessed over HTTP](screenshots/09-http-portal.png)

### DHCP relay and renewal

I verified the centralized DHCP pool, router helper address and wireless lease renewal. The guest obtained `10.192.0.101/25` after releasing its original address.

![DHCP release and renewal](screenshots/22-dhcp-release-renew.png)

### Remote device administration

![Authenticated SSH sessions](screenshots/12-ssh-access.png)

I included 29 screenshots covering the original checks and the expanded verification session, including all four web-access combinations, both routing tables, wireless access, DHCP relay and renewal, traceroute, all three switch MAC tables and representative static endpoint settings. See my [test results](docs/test-results.md) and [complete screenshot index](screenshots/README.md).

## Reproducible configuration audit

I included a standard-library Python script to validate the exported addressing plan, DHCP pool, gateway assignments, DNS mappings and link counts.

```bash
python3 tools/validate_plan.py
```

[Static audit results](docs/static-audit.txt) | [Network plan JSON](data/network-plan.json) | [Portal HTML](web/index.html)

The script checks documentation consistency; it does not open or run Packet Tracer or prove live traffic delivery. I used AI assistance to prepare the diagram, audit script, portal HTML and portfolio documentation from my saved configuration and actual test evidence.

## Scope and future improvements

I built this network as an academic simulation, not a production deployment. Guest wireless currently shares the IT LAN without isolation. In a future version, I would like to introduce separate guest segmentation, access control lists, SSH management on the remaining switches and redundancy.

I included the [Packet Tracer simulation](simulation/Multi-LAN-Enterprise-Network.pkt) for hands-on review. Open it with Cisco Packet Tracer 9.0.1 or a compatible version and follow the [reproduction guide](docs/live-verification.md). I use the embedded credentials and SSH keys only for this isolated lab; none of the passwords are reused on real accounts or networks. See my [release and security notes](docs/release-review.md) for the remaining publication checks.

## Author

**Yuvraj Singh**

Bachelor of Computer Information Systems Student  
University of the Fraser Valley
