import requests


def get_ip_info(ip):

    # =========================
    # HANDLE EMPTY / INTERNAL IPS
    # =========================
    if not ip:
        return {
            "country": "Unknown",
            "city": "Unknown",
            "asn": "Unknown"
        }

    ip = str(ip).strip()

    if ip.lower() in ["internal", "localhost", "127.0.0.1"]:
        return {
            "country": "Internal",
            "city": "Local",
            "asn": "Private Network"
        }

    try:

        # =========================
        # GEOIP LOOKUP
        # =========================
        response = requests.get(
            f"https://ipwho.is/{ip}",
            timeout=5
        )

        data = response.json()

        # =========================
        # DEBUG RESPONSE
        # =========================
        print(f"[GEOIP] Lookup for {ip}: {data}")

        # =========================
        # API FAILURE CHECK
        # =========================
        if data.get("success") is False:

            print(f"[GEOIP ERROR] API lookup failed for {ip}")

            return {
                "country": "Unknown",
                "city": "Unknown",
                "asn": "Unknown"
            }

        # =========================
        # EXTRACT DATA
        # =========================
        country = data.get("country") or "Unknown"

        city = data.get("city") or "Unknown"

        # connection object
        connection = data.get("connection") or {}

        # ISP / ASN
        asn = (
            connection.get("isp")
            or connection.get("org")
            or connection.get("asn")
            or "Unknown"
        )

        return {
            "country": country,
            "city": city,
            "asn": asn
        }

    except requests.exceptions.Timeout:

        print(f"[GEOIP ERROR] Timeout for {ip}")

    except requests.exceptions.ConnectionError:

        print(f"[GEOIP ERROR] Connection failed for {ip}")

    except Exception as e:

        print(f"[GEOIP ERROR] {e}")

    # =========================
    # FALLBACK
    # =========================
    return {
        "country": "Unknown",
        "city": "Unknown",
        "asn": "Unknown"
    }
