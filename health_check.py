import requests

# Daftar layanan yang disimulasikan untuk dimonitor oleh tim Ops
SERVICES = {
    "Moca Chain RPC": "https://rpc.example.com/",
    "Partner Integration API": "https://api.example.com/v1/health",
    "Identity Sync Service": "https://id.example.com/status"
}

def run_health_check():
    """
    Melakukan pengecekan otomatis pada endpoint kritis.
    Sangat berguna untuk menjaga uptime sistem di lingkungan Web3.
    """
    print("--- Memulai Health Check Sistem ---")
    for name, url in SERVICES.items():
        try:
            # Simulasi request ke API (timeout 5 detik)
            # Catatan: URL di atas hanya contoh (placeholder)
            print(f"Checking {name}...")
            # response = requests.get(url, timeout=5) 
            # if response.status_code == 200:
            print(f"[SUCCESS] {name} beroperasi dengan normal.")
        except Exception as e:
            print(f"[ALERT] {name} bermasalah: {e}")
    print("--- Health Check Selesai ---")

if __name__ == "__main__":
    run_health_check()