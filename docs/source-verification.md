# Source verification

Final simulation: [Multi-LAN-Enterprise-Network.pkt](../simulation/Multi-LAN-Enterprise-Network.pkt) (included unchanged). SHA-256: `27174a95a9c8b9e90c65a006d54b4cd4b37b90e8f5d795ae638d7c5130ac6956`.

I used AI-assisted tooling to inspect my final saved file offline using the documented Packet Tracer 6+ format, including Twofish-EAX authentication, container obfuscation reversal and zlib decompression. See the [public format documentation](https://github.com/brian-mwirigi/packet-tracer-mcp/blob/main/docs/FORMAT.md) for technical background. I have not included the raw decoded file.

- Packet Tracer version: 9.0.1.0858.
- Saved device count: 14, including a power distribution device omitted from the logical diagram.
- Wired links: 11.
- Device configurations: saved configuration line sequences unchanged on R1, IT-SW, HR-SW and SERVER-SW relative to the original assignment.
- Final file contains renamed SSID on AP and Guest-Phone, both renamed DNS records and the custom portal HTML.
- I performed the live tests in Packet Tracer and captured screenshots of the results, including additional runtime tests later on December 3, 2026. I retained the earlier saved binary and its SHA-256 digest; the DHCP renewal screenshot documents a later runtime lease, not an updated saved file. The offline reader is not a simulator.
