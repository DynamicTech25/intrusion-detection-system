class Baseline:
    def __init__(self):
        self.ip_counts = {}
        self.total_requests = 0

    def update(self, ip):
        """
        Updates baseline statistics during learning phase.
        """
        self.total_requests += 1

        if ip not in self.ip_counts:
            self.ip_counts[ip] = 0

        self.ip_counts[ip] += 1

    def get_avg_rate(self):
        """
        Returns average request rate per IP (simple baseline metric)
        """
        if not self.ip_counts:
            return 0

        return self.total_requests / len(self.ip_counts)

    def summary(self):
        return {
            "total_requests": self.total_requests,
            "unique_ips": len(self.ip_counts),
            "avg_rate": self.get_avg_rate()
        }
