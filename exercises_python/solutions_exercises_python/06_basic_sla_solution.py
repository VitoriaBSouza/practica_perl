def compute_sla(priority, latency):
    if priority == "P1" and latency > 200:
        return "HIGH"
    elif priority == "P2" and latency > 300:
        return "MEDIUM"
    return "LOW"


print(compute_sla("P1", 350))  # HIGH
print(compute_sla("P2", 250))  # LOW
print(compute_sla("P2", 400))  # MEDIUM