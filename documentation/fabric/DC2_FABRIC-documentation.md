# DC2_FABRIC

## Table of Contents

- [Fabric Switches and Management IP](#fabric-switches-and-management-ip)
  - [Fabric Switches with inband Management IP](#fabric-switches-with-inband-management-ip)
- [Fabric Topology](#fabric-topology)
- [Fabric IP Allocation](#fabric-ip-allocation)
  - [Fabric Point-To-Point Links](#fabric-point-to-point-links)
  - [Point-To-Point Links Node Allocation](#point-to-point-links-node-allocation)
  - [Loopback Interfaces (BGP EVPN Peering)](#loopback-interfaces-bgp-evpn-peering)
  - [Loopback0 Interfaces Node Allocation](#loopback0-interfaces-node-allocation)
  - [VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)](#vtep-loopback-vxlan-tunnel-source-interfaces-vteps-only)
  - [VTEP Loopback Node allocation](#vtep-loopback-node-allocation)

## Fabric Switches and Management IP

| POD | Type | Node | Management IP | Platform | Provisioned in CloudVision | Serial Number |
| --- | ---- | ---- | ------------- | -------- | -------------------------- | ------------- |
| DC2_FABRIC | l3leaf | dc2-leaf1 | 192.168.0.22/24 | 7050SX3-48YC8 | Provisioned | - |
| DC2_FABRIC | l3leaf | dc2-leaf2 | 192.168.0.23/24 | 7050SX3-48YC8 | Provisioned | - |
| DC2_FABRIC | l3leaf | dc2-leaf3 | 192.168.0.24/24 | 7050SX3-48YC8 | Provisioned | - |
| DC2_FABRIC | l3leaf | dc2-leaf4 | 192.168.0.25/24 | 7050SX3-48YC8 | Provisioned | - |
| DC2_FABRIC | spine | dc2-spine1 | 192.168.0.20/24 | 7500R3 | Provisioned | - |
| DC2_FABRIC | spine | dc2-spine2 | 192.168.0.21/24 | 7500R3 | Provisioned | - |

> Provision status is based on Ansible inventory declaration and do not represent real status from CloudVision.

### Fabric Switches with inband Management IP

| POD | Type | Node | Management IP | Inband Interface |
| --- | ---- | ---- | ------------- | ---------------- |

## Fabric Topology

| Type | Node | Node Interface | Peer Type | Peer Node | Peer Interface |
| ---- | ---- | -------------- | --------- | --------- | -------------- |
| l3leaf | dc2-leaf1 | Ethernet49/1 | spine | dc2-spine1 | Ethernet1 |
| l3leaf | dc2-leaf1 | Ethernet50/1 | spine | dc2-spine2 | Ethernet1 |
| l3leaf | dc2-leaf1 | Ethernet55/1 | mlag_peer | dc2-leaf2 | Ethernet55/1 |
| l3leaf | dc2-leaf1 | Ethernet56/1 | mlag_peer | dc2-leaf2 | Ethernet56/1 |
| l3leaf | dc2-leaf2 | Ethernet49/1 | spine | dc2-spine1 | Ethernet2 |
| l3leaf | dc2-leaf2 | Ethernet50/1 | spine | dc2-spine2 | Ethernet2 |
| l3leaf | dc2-leaf3 | Ethernet49/1 | spine | dc2-spine1 | Ethernet3 |
| l3leaf | dc2-leaf3 | Ethernet50/1 | spine | dc2-spine2 | Ethernet3 |
| l3leaf | dc2-leaf3 | Ethernet55/1 | mlag_peer | dc2-leaf4 | Ethernet55/1 |
| l3leaf | dc2-leaf3 | Ethernet56/1 | mlag_peer | dc2-leaf4 | Ethernet56/1 |
| l3leaf | dc2-leaf4 | Ethernet49/1 | spine | dc2-spine1 | Ethernet4 |
| l3leaf | dc2-leaf4 | Ethernet50/1 | spine | dc2-spine2 | Ethernet4 |

## Fabric IP Allocation

### Fabric Point-To-Point Links

| Uplink IPv4 Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ---------------- | ------------------- | ------------------ | ------------------ |
| 10.2.0.0/24 | 256 | 16 | 6.25 % |

### Point-To-Point Links Node Allocation

| Node | Node Interface | Node IP Address | Peer Node | Peer Interface | Peer IP Address |
| ---- | -------------- | --------------- | --------- | -------------- | --------------- |
| dc2-leaf1 | Ethernet49/1 | 10.2.0.9/31 | dc2-spine1 | Ethernet1 | 10.2.0.8/31 |
| dc2-leaf1 | Ethernet50/1 | 10.2.0.11/31 | dc2-spine2 | Ethernet1 | 10.2.0.10/31 |
| dc2-leaf2 | Ethernet49/1 | 10.2.0.13/31 | dc2-spine1 | Ethernet2 | 10.2.0.12/31 |
| dc2-leaf2 | Ethernet50/1 | 10.2.0.15/31 | dc2-spine2 | Ethernet2 | 10.2.0.14/31 |
| dc2-leaf3 | Ethernet49/1 | 10.2.0.17/31 | dc2-spine1 | Ethernet3 | 10.2.0.16/31 |
| dc2-leaf3 | Ethernet50/1 | 10.2.0.19/31 | dc2-spine2 | Ethernet3 | 10.2.0.18/31 |
| dc2-leaf4 | Ethernet49/1 | 10.2.0.21/31 | dc2-spine1 | Ethernet4 | 10.2.0.20/31 |
| dc2-leaf4 | Ethernet50/1 | 10.2.0.23/31 | dc2-spine2 | Ethernet4 | 10.2.0.22/31 |

### Loopback Interfaces (BGP EVPN Peering)

| Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------- | ------------------- | ------------------ | ------------------ |
| 10.2.255.0/24 | 256 | 6 | 2.35 % |

### Loopback0 Interfaces Node Allocation

| POD | Node | Loopback0 |
| --- | ---- | --------- |
| DC2_FABRIC | dc2-leaf1 | 10.2.255.5/32 |
| DC2_FABRIC | dc2-leaf2 | 10.2.255.6/32 |
| DC2_FABRIC | dc2-leaf3 | 10.2.255.7/32 |
| DC2_FABRIC | dc2-leaf4 | 10.2.255.8/32 |
| DC2_FABRIC | dc2-spine1 | 10.2.255.1/32 |
| DC2_FABRIC | dc2-spine2 | 10.2.255.2/32 |

### VTEP Loopback VXLAN Tunnel Source Interfaces (VTEPs Only)

| VTEP Loopback Pool | Available Addresses | Assigned addresses | Assigned Address % |
| ------------------ | ------------------- | ------------------ | ------------------ |
| 10.2.254.0/24 | 256 | 4 | 1.57 % |

### VTEP Loopback Node allocation

| POD | Node | Loopback1 |
| --- | ---- | --------- |
| DC2_FABRIC | dc2-leaf1 | 10.2.254.5/32 |
| DC2_FABRIC | dc2-leaf2 | 10.2.254.5/32 |
| DC2_FABRIC | dc2-leaf3 | 10.2.254.7/32 |
| DC2_FABRIC | dc2-leaf4 | 10.2.254.7/32 |
