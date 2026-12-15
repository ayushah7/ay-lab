#!/usr/bin/env python3
"""
Self-service VLAN provisioning tool for PRU dual-campus fabric.
Creates a branch, updates the site's network services YAML, and opens a PR.

Usage: python3 provisioner.py

Requires: GITHUB_TOKEN environment variable set with repo access.
"""

import ipaddress
import os
import sys

try:
    import requests
except ImportError:
    print("Error: 'requests' package required. Install with: pip3 install requests")
    sys.exit(1)

REPO_OWNER = "ayushah7"
REPO_NAME = "pru"
BASE_BRANCH = "main"

SITE_FILES = {
    "1": "group_vars/SITE1_NETWORK_SERVICES.yml",
    "2": "group_vars/SITE2_NETWORK_SERVICES.yml",
}


def get_headers():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Error: GITHUB_TOKEN environment variable not set.")
        print("Generate one at: https://github.com/settings/tokens")
        sys.exit(1)
    return {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3+json",
    }


def get_file_content(headers, file_path):
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{file_path}?ref={BASE_BRANCH}"
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    data = resp.json()
    import base64
    content = base64.b64decode(data["content"]).decode("utf-8")
    return content, data["sha"]


def create_branch(headers, branch_name):
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/git/refs/heads/{BASE_BRANCH}"
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    sha = resp.json()["object"]["sha"]

    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/git/refs"
    resp = requests.post(url, headers=headers, json={
        "ref": f"refs/heads/{branch_name}",
        "sha": sha,
    })
    resp.raise_for_status()
    print(f"  Created branch: {branch_name}")


def update_file(headers, file_path, branch_name, new_content, sha, message):
    import base64
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/contents/{file_path}"
    resp = requests.put(url, headers=headers, json={
        "message": message,
        "content": base64.b64encode(new_content.encode()).decode(),
        "sha": sha,
        "branch": branch_name,
    })
    resp.raise_for_status()
    print(f"  Updated: {file_path}")


def create_pr(headers, branch_name, title, body):
    url = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}/pulls"
    resp = requests.post(url, headers=headers, json={
        "title": title,
        "body": body,
        "head": branch_name,
        "base": BASE_BRANCH,
    })
    resp.raise_for_status()
    pr_url = resp.json()["html_url"]
    print(f"  Pull request created: {pr_url}")
    return pr_url


def build_svi_block(vlan_id, vlan_name, subnet):
    network = ipaddress.ip_network(subnet, strict=False)
    hosts = list(network.hosts())
    virtual_ip = f"{hosts[0]}/{network.prefixlen}"

    return (
        f"          - id: {vlan_id}\n"
        f"            name: {vlan_name}\n"
        f"            enabled: true\n"
        f"            tags: [{vlan_name.lower()}]\n"
        f"            ip_address_virtual: {virtual_ip}\n"
    )


def main():
    print("\n=== PRU VLAN Provisioner ===\n")

    site = input("Which site? (1 or 2): ").strip()
    if site not in SITE_FILES:
        print("Error: Invalid site. Choose 1 or 2.")
        sys.exit(1)

    vlan_id = input("VLAN ID: ").strip()
    if not vlan_id.isdigit() or not (1 <= int(vlan_id) <= 4094):
        print("Error: VLAN ID must be between 1 and 4094.")
        sys.exit(1)

    vlan_name = input("VLAN name (e.g., IOT, SECURITY): ").strip().upper()
    if not vlan_name:
        print("Error: VLAN name cannot be empty.")
        sys.exit(1)

    subnet = input("Subnet (CIDR, e.g., 10.1.60.0/24): ").strip()
    try:
        ipaddress.ip_network(subnet, strict=False)
    except ValueError:
        print("Error: Invalid subnet.")
        sys.exit(1)

    svi_block = build_svi_block(vlan_id, vlan_name, subnet)
    branch_name = f"add-vlan-{vlan_id}-{vlan_name.lower()}"
    file_path = SITE_FILES[site]

    print(f"\n--- Preview ---")
    print(f"Site: {site}")
    print(f"VLAN: {vlan_id} ({vlan_name})")
    print(f"Subnet: {subnet}")
    print(f"File: {file_path}")
    print(f"Branch: {branch_name}")
    print(f"\nSVI block to add:")
    print(svi_block)

    confirm = input("Proceed? (y/n): ").strip().lower()
    if confirm != "y":
        print("Cancelled.")
        sys.exit(0)

    headers = get_headers()

    print("\nProvisioning...")

    content, sha = get_file_content(headers, file_path)

    new_content = content.rstrip("\n") + "\n" + svi_block

    create_branch(headers, branch_name)
    update_file(headers, file_path, branch_name, new_content, sha,
                f"Add VLAN {vlan_id} {vlan_name} to Site {site}")

    pr_url = create_pr(
        headers,
        branch_name,
        f"Add VLAN {vlan_id} {vlan_name} to Site {site}",
        f"## Summary\n\n"
        f"- Add VLAN {vlan_id} ({vlan_name}) to Site {site}\n"
        f"- Subnet: {subnet}\n\n"
        f"## Test plan\n\n"
        f"- [ ] Dev workflow passes (lint + AVD build)\n"
        f"- [ ] Review generated configs in PR diff\n"
        f"- [ ] Merge to deploy to staging (ACT lab)\n"
        f"- [ ] ANTA validation passes\n"
        f"- [ ] Create release to deploy to production (CVaaS)\n"
    )

    print(f"\nDone! Review and merge the PR at: {pr_url}")


if __name__ == "__main__":
    main()
