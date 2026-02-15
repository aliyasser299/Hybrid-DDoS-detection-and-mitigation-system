import subprocess

def block_ip(ip):
    check = subprocess.run(
        ["iptables", "-C", "INPUT", "-s", ip, "-j", "DROP"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if check.returncode == 0:
        return

    subprocess.run(
        ["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    print(f"[MITIGATION] Blocked {ip}")

def mitigate(offenders):
    if not offenders:
        print("[MITIGATION] No offending IPs")
        return

    for ip in offenders:
        block_ip(ip)
