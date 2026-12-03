# Security and release review

My updated simulation contains local device credentials, wireless shared-key fields and SSH key material. An AI-assisted offline inspection confirmed the updated SSID, DNS names and portal content. I have included my tested simulation unchanged in this private-ready package. I use all of its passwords exclusively for the lab. Authentication material remains inside the binary, but I omit it from the separate documentation and configuration excerpts. I have not included raw decoded XML. I keep my original coursework and tested portfolio copy separate.

Before making my repository public, I need to confirm that my course permits publication, ideally after assessment. Until then, I will keep the repository private. Although my passwords are lab-only, I still need to review saved profile data and embedded key material before public distribution. I have not sanitized the binary or independently retested it after packaging. Do not reuse its passwords or SSH keys on real accounts or networks.

I used three physical router interfaces rather than VLAN trunks. Wireless guests share the IT LAN. I have not implemented or verified production-grade guest isolation, ACLs, redundancy or SSH on HR-SW/SERVER-SW, and I do not claim to have performed a production security assessment. I included selected configuration snippets rather than complete importable configurations.

I documented my original and expanded tests and their limitations in [functional verification](test-results.md).
