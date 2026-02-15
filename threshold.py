THRESHOLDS = {
    "pps": 200,
    "syn": 40,
    "udp": 50,
    "icmp": 10,
    "entropy": 3.5
}

def threshold_detect(features):
    pps, ip_count, syn, udp, icmp, entropy, avg_size = features

    if pps > THRESHOLDS["pps"]:
        return True
    elif syn > THRESHOLDS["syn"]:
        return True
    elif udp > THRESHOLDS["udp"]:
        return True
    elif icmp > THRESHOLDS["icmp"]:
        return True
    elif entropy > THRESHOLDS["entropy"]:
        return True
    else: return False
