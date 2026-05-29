import requests


def get_ip_info(ip):
    """
    Fetch GeoIP / ASN information
    """

    try:
        # skip internal/local IPs
        if ip in ["internal", "127.0.0.1", "localhost"]:
            return {
                "country": "LOCAL",
                "asn": "LOCAL"
            }

        url = f"http://ip-api.com/json/{ip}"

        response = requests.get(url, timeout=3)

        data = response.json()

        if data.get("status") != "success":
            return {
                "country": "UNKNOWN",
                "asn": "UNKNOWN"
            }

        return {
            "country": data.get("country", "UNKNOWN"),
            "asn": data.get("isp", "UNKNOWN")
        }

    except Exception as e:
        print(f"[THREAT INTEL ERROR] {e}")

        return {
            "country": "UNKNOWN",
            "asn": "UNKNOWN"
        }
