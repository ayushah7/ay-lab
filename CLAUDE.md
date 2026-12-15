# Ay-Lab - Arista AVD 6.x Network Automation

## Project Overview

This is an Arista Validated Design (AVD) 6.x repository for a lab called "Ay-Lab" with 3 sites:

- **DC1**: 10 switches, eBGP L3LS with EVPN/VXLAN (2 spines, 4 L3 leafs, 2 border leafs, 2 L2 leafs)
- **DC2**: 6 switches, eBGP L3LS with EVPN/VXLAN (2 spines, 4 L3 leafs)
- **Campus**: 8 switches, L2LS (2 spines, 4 leafs, 2 border leafs)
- **DCI**: eBGP L3 edge links between DC1 border leafs and DC2/Campus border leafs

Total: 24 switches.

## Directory Structure

- `group_vars/` - AVD group variable files defining fabric topology, network services, and connected endpoints
- `playbooks/` - Ansible playbooks for build, deploy, ANTA validation, and onboarding
- `intended/configs/` - Generated EOS device configurations (output of build)
- `intended/structured_configs/` - Generated structured YAML configs (output of build)
- `documentation/` - Generated fabric documentation
- `anta/` - ANTA test catalogs
- `digital_twin/` - Digital twin topology files for ACT
- `.github/workflows/` - CI/CD pipelines (dev, staging, prod)

## Key Commands

```bash
make install          # Install Python deps and Ansible collections
make build            # Build all 3 sites
make build-dc1        # Build DC1 only
make build-dc2        # Build DC2 only
make build-campus     # Build Campus only
make build-dt         # Build digital twin configs
make deploy-cvp       # Deploy to CVaaS (production)
make deploy-onprem    # Deploy to on-prem CVP (staging)
make anta             # Run ANTA validation on all sites
make onboard          # Onboard devices to CVaaS
make staging          # Full staging pipeline (build DT + deploy on-prem + ANTA)
make clean            # Remove generated files
```

## Technology Stack

- **AVD version**: 6.x (pyavd[ansible]>=6.0.0, arista.avd collection>=6.0.0)
- **Ansible**: ansible-core>=2.17
- **Underlay**: eBGP (DCs), L2LS (Campus)
- **Overlay**: eBGP EVPN (DCs)
- **CVaaS**: cv-prod-us-4.arista.io

## Network Design

### ASN Assignments
- DC1 Spines: 65100, Leaf Pair 1: 65101, Leaf Pair 2: 65102, Border: 65103
- DC2 Spines: 65200, Leaf Pair 1: 65201, Leaf Pair 2: 65202
- Campus Spines: 65300

### IP Addressing
- DC1 P2P: 10.1.0.0/24, Loopback0: 10.1.255.0/24, VTEP: 10.1.254.0/24
- DC2 P2P: 10.2.0.0/24, Loopback0: 10.2.255.0/24, VTEP: 10.2.254.0/24
- DCI Links: 10.255.1.0/24
- Management: 192.168.0.10-33/24

### Network Services
- PROD VRF (VNI 10): VLAN 10 Web (10.10.10.0/24), VLAN 20 App (10.10.20.0/24)
- DEV VRF (VNI 11): VLAN 30 Dev (10.10.30.0/24), VLAN 40 Test (10.10.40.0/24)

## ACT Lab Critical Notes

- NEVER set mgmt_gateway - ACT manages its own default route
- DNS must be 169.254.169.254
- Management interface is Management1 in default VRF
- Local user: cvpadmin / cvp123!
- TerminAttr CVaaS address: apiserver.cv-prod-us-4.arista.io:443

## CI/CD Pipeline

1. **dev.yml**: On branch push - lint YAML, build configs, commit generated configs
2. **deploy_staging.yml**: On merge to main - build DT, deploy to on-prem CVP, run ANTA, post step summary
3. **deploy_prod.yml**: On release - deploy to CVaaS (production)

## Conventions

- All inventory hosts use `ansible_host` for management IP
- MLAG pairs are defined in `node_groups` within fabric YAML
- DCI links are defined using `l3_edge.p2p_links` in DC1_FABRIC.yml
- Node type is set via `type:` in the inventory group's group_vars (spine, l3leaf, l2leaf, leaf)
- Campus uses L2LS design with `type: spine` and `type: leaf`
