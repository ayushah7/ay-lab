# Ay-Lab Topology Diagram

```
                              ┌─────────────────────────────────────────────────────────────────────────────────────┐
                              │                              CloudVision (CVaaS)                                   │
                              │                        www.cv-prod-us-4.arista.io                                  │
                              └─────────────────────────────────────────────────────────────────────────────────────┘

    ┌──────────────────────────────────────────────────────────┐         ┌──────────────────────────────────────────┐
    │                     DC1 (eBGP L3LS EVPN/VXLAN)          │   DCI   │            DC2 (eBGP L3LS EVPN/VXLAN)    │
    │                        ASN: 65100                       │◄───────►│               ASN: 65200                 │
    │                                                          │         │                                          │
    │   ┌──────────┐          ┌──────────┐                     │         │    ┌──────────┐          ┌──────────┐    │
    │   │dc1-spine1│          │dc1-spine2│                     │         │    │dc2-spine1│          │dc2-spine2│    │
    │   │  7500R3  │          │  7500R3  │                     │         │    │  7500R3  │          │  7500R3  │    │
    │   │ AS 65100 │          │ AS 65100 │                     │         │    │ AS 65200 │          │ AS 65200 │    │
    │   └────┬─────┘          └─────┬────┘                     │         │    └────┬─────┘          └─────┬────┘    │
    │        │                      │                          │         │         │                      │         │
    │   ┌────┴──────────────────────┴────┐                     │         │    ┌────┴──────────────────────┴────┐    │
    │   │                                │                     │         │    │                                │    │
    │ ┌─┴────────┐  ┌──────────┐  ┌──────┴───┐  ┌──────────┐  │         │  ┌─┴────────┐  ┌──────────┐         │    │
    │ │dc1-leaf1 │  │dc1-leaf2 │  │dc1-leaf3 │  │dc1-leaf4 │  │         │  │dc2-leaf1 │  │dc2-leaf2 │         │    │
    │ │7050SX3   │  │7050SX3   │  │7050SX3   │  │7050SX3   │  │         │  │7050SX3   │  │7050SX3   │         │    │
    │ │AS 65101  │  │AS 65101  │  │AS 65102  │  │AS 65102  │  │         │  │AS 65201  │  │AS 65201  │         │    │
    │ └──MLAG────┘  └──MLAG────┘  └──MLAG──┬─┘  └─┬─MLAG──┘  │         │  └──MLAG──┬─┘  └─┬─MLAG──┘         │    │
    │   Pair 1          Pair 1    Pair 2   │      │  Pair 2   │         │  Pair 1   │      │  Pair 1          │    │
    │                                      │      │           │         │  (EVPN GW)│      │(EVPN GW)         │    │
    │                              ┌───────┴──────┴───┐       │         │           │      │                   │    │
    │                              │                   │       │         │  ┌────────┴──────┴───────┐           │    │
    │                         ┌────┴─────┐  ┌─────┴───┐       │         │  │dc2-leaf3 │  │dc2-leaf4 │           │    │
    │                         │dc1-oleaf1│  │dc1-oleaf2│      │         │  │7050SX3   │  │7050SX3   │           │    │
    │                         │ 720XP    │  │ 720XP    │      │         │  │AS 65202  │  │AS 65202  │           │    │
    │                         │ L2 Leaf  │  │ L2 Leaf  │      │         │  └──MLAG────┘  └──MLAG────┘           │    │
    │                         └──────────┘  └──────────┘      │         │    Pair 2          Pair 2             │    │
    │                                                          │         │                                          │
    │   ┌──────────┐          ┌──────────┐                     │         └──────────────────────────────────────────┘
    │   │dc1-bord1 │          │dc1-bord2 │                     │
    │   │7280SR3   │          │7280SR3   │◄── EVPN Gateway ──► DC2-leaf1/2
    │   │AS 65103  │          │AS 65103  │
    │   └──MLAG────┘          └──MLAG────┘
    │     Pair 3                Pair 3                          │
    │          │                     │                          │
    └──────────┼─────────────────────┼──────────────────────────┘
               │        DCI         │
               │     (eBGP L3)      │
    ┌──────────┼─────────────────────┼──────────────────────────┐
    │          │                     │                          │
    │   ┌──────┴───┐          ┌──────┴───┐                     │
    │   │campus-   │          │campus-   │                     │
    │   │spine1    │          │spine2    │                     │
    │   │  750-X3  │          │  750-X3  │                     │
    │   │ AS 65300 │          │ AS 65300 │                     │
    │   └────┬─────┘          └─────┬────┘                     │
    │        │                      │                          │
    │   ┌────┴──────────────────────┴────┐                     │
    │   │                                │                     │
    │ ┌─┴──────────┐  ┌──────────┐  ┌───┴────────┐  ┌──────────┐
    │ │campus-leaf1│  │campus-   │  │campus-leaf3│  │campus-   │
    │ │  720XP     │  │leaf2     │  │  720XP     │  │leaf4     │
    │ └──MLAG──────┘  └──MLAG───┘  └──MLAG──────┘  └──MLAG───┘│
    │    Pair 1          Pair 1       Pair 2          Pair 2    │
    │                                                          │
    │                Campus (L2LS) — ASN 65300                 │
    └──────────────────────────────────────────────────────────┘

    ┌────────────┐    ┌────────────┐
    │    CVP     │    │    AVD     │
    │192.168.0.5 │    │192.168.0.6 │
    │ v2026.2.3  │    │  Ubuntu    │
    └────────────┘    └────────────┘
```

## Device Summary

| Device | Platform | ASN | Mgmt IP | Site | Role |
|--------|----------|-----|---------|------|------|
| dc1-spine1 | 7500R3 | 65100 | 192.168.0.10 | DC1 | Spine |
| dc1-spine2 | 7500R3 | 65100 | 192.168.0.11 | DC1 | Spine |
| dc1-leaf1 | 7050SX3 | 65101 | 192.168.0.12 | DC1 | L3 Leaf (MLAG Pair 1) |
| dc1-leaf2 | 7050SX3 | 65101 | 192.168.0.13 | DC1 | L3 Leaf (MLAG Pair 1) |
| dc1-leaf3 | 7050SX3 | 65102 | 192.168.0.14 | DC1 | L3 Leaf (MLAG Pair 2) |
| dc1-leaf4 | 7050SX3 | 65102 | 192.168.0.15 | DC1 | L3 Leaf (MLAG Pair 2) |
| dc1-bord1 | 7280SR3 | 65103 | 192.168.0.16 | DC1 | Border Leaf / EVPN GW |
| dc1-bord2 | 7280SR3 | 65103 | 192.168.0.17 | DC1 | Border Leaf / EVPN GW |
| dc1-oleaf1 | 720XP | — | 192.168.0.18 | DC1 | L2 Leaf |
| dc1-oleaf2 | 720XP | — | 192.168.0.19 | DC1 | L2 Leaf |
| dc2-spine1 | 7500R3 | 65200 | 192.168.0.20 | DC2 | Spine |
| dc2-spine2 | 7500R3 | 65200 | 192.168.0.21 | DC2 | Spine |
| dc2-leaf1 | 7050SX3 | 65201 | 192.168.0.22 | DC2 | L3 Leaf / EVPN GW |
| dc2-leaf2 | 7050SX3 | 65201 | 192.168.0.23 | DC2 | L3 Leaf / EVPN GW |
| dc2-leaf3 | 7050SX3 | 65202 | 192.168.0.24 | DC2 | L3 Leaf |
| dc2-leaf4 | 7050SX3 | 65202 | 192.168.0.25 | DC2 | L3 Leaf |
| campus-spine1 | 750-X3 | 65300 | 192.168.0.26 | Campus | Spine |
| campus-spine2 | 750-X3 | 65300 | 192.168.0.27 | Campus | Spine |
| campus-leaf1 | 720XP | — | 192.168.0.28 | Campus | Leaf |
| campus-leaf2 | 720XP | — | 192.168.0.29 | Campus | Leaf |
| campus-leaf3 | 720XP | — | 192.168.0.30 | Campus | Leaf |
| campus-leaf4 | 720XP | — | 192.168.0.31 | Campus | Leaf |
| CVP | — | — | 192.168.0.5 | Infra | CloudVision |
| AVD | — | — | 192.168.0.6 | Infra | Jump Host |

## DCI Links

| Link | Node A | Interface | Node B | Interface | Type |
|------|--------|-----------|--------|-----------|------|
| 1 | dc1-bord1 | Eth1 | dc2-leaf1 | Eth7 | eBGP L3 |
| 2 | dc1-bord1 | Eth2 | dc2-leaf2 | Eth7 | eBGP L3 |
| 3 | dc1-bord2 | Eth3 | dc2-leaf1 | Eth8 | eBGP L3 |
| 4 | dc1-bord2 | Eth4 | dc2-leaf2 | Eth8 | eBGP L3 |
| 5 | dc1-bord1 | Eth5 | campus-spine1 | Eth10 | eBGP L3 |
| 6 | dc1-bord1 | Eth6 | campus-spine2 | Eth10 | eBGP L3 |
| 7 | dc1-bord2 | Eth7 | campus-spine1 | Eth11 | eBGP L3 |
| 8 | dc1-bord2 | Eth8 | campus-spine2 | Eth11 | eBGP L3 |

## Network Services

| VRF | VNI | VLAN | Name | Subnet |
|-----|-----|------|------|--------|
| PROD | 10 | 10 | Web | 10.10.10.0/24 |
| PROD | 10 | 20 | App | 10.10.20.0/24 |
| DEV | 11 | 30 | Dev | 10.10.30.0/24 |
| DEV | 11 | 40 | Test | 10.10.40.0/24 |
