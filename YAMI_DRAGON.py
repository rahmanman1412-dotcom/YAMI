import os
import time
import socket
import subprocess
import requests
from datetime import datetime
from urllib.parse import urlparse

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    clear()
    print("\033[31m" + """
    ╔════════════════════════════════════════════╗
    ║     DARKORIGIN v1 - Mryagami | DragonForce ║
    ║   Cari IP Asal Vercel / Cloudflare         ║
    ╚════════════════════════════════════════════╝
    \033[0m""")

def warning():
    print("\033[33m" + """
    PERINGATAN KERAS:
    Tool ini untuk EDUKASI & PENTEST SAHAJA.
    Guna untuk bobol / serang tanpa izin = JENAYAH SIBER.
    Hukuman: Penjara 7 tahun + denda RM150,000 (Akta Komputer 1997).
    Pemilik tool TAK bertanggungjawab.
    Hasil disimpan di file rahsia – jangan share.
    \033[0m""")
    input("Tekan ENTER untuk teruskan (atau Ctrl+C untuk stop)...")

def get_timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def save_result(content, domain):
    ts = get_timestamp()
    filename = f"origin_{domain}_{ts}.txt"
    with open(filename, "w") as f:
        f.write(content)
    print(f"\033[32mHasil disimpan di: {filename}\033[0m")
    print("JANGAN share file ni. Hapus kalau tak guna lagi.")

def run_cmd(cmd):
    try:
        result = subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.STDOUT)
        return result.strip()
    except:
        return "Gagal jalankan command"

def check_headers(domain):
    try:
        r = requests.head(f"http://{domain}", timeout=5, allow_redirects=True)
        headers = r.headers
        server = headers.get("Server", "Tak ada")
        cf_ray = headers.get("CF-RAY", None)
        vercel = headers.get("x-vercel-id", None)
        if cf_ray:
            return "Cloudflare (proxy aktif)"
        elif vercel:
            return "Vercel (edge aktif)"
        elif "LiteSpeed" in server or "nginx" in server or "Apache" in server:
            return f"Langsung: {server}"
        else:
            return f"Lain: {server}"
    except:
        return "Tak dapat header (timeout/block)"

def main():
    banner()
    warning()
    
    domain = input("\033[33mMasukkan domain (contoh: poloss.my.id): \033[0m").strip()
    if not domain:
        print("Domain tak boleh kosong.")
        sys.exit(1)
    
    result = []
    result.append(f"Target: {domain}")
    result.append(f"Tarikh: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    result.append("="*50)
    
    
    result.append("DNS lookup (dig):")
    dns = run_cmd(f"dig +short {domain}")
    result.append(dns or "Tak jumpa IP")
    
    
    result.append("\nHeader check:")
    header_info = check_headers(domain)
    result.append(header_info)
    
    
    result.append("\nSubdomain cepat (subfinder):")
    print("Mencari subdomain... (sabar sikit)")
    sub_cmd = f"subfinder -d {domain} -all -silent"
    subs = run_cmd(sub_cmd)
    result.append(subs or "Subfinder tak jumpa / tak install")
    
    
    result.append("\nHistorical DNS (manual):")
    result.append("Buka link ni sendiri:")
    result.append(f"https://viewdns.info/iphistory/?domain={domain}")
    result.append(f"https://dnsdumpster.com (cari {domain})")
    
    
    result.append("\nKESIMPULAN:")
    if "Vercel" in header_info:
        result.append("Domain pakai Vercel – IP asal disembunyi kuat.")
        result.append("Susah dapat backend IP tanpa leak internal.")
    elif "Cloudflare" in header_info:
        result.append("Domain pakai Cloudflare – cuba subdomain tak proxy.")
    else:
        result.append("Tiada CDN kuat kelihatan – IP dari dig mungkin dah IP asal.")
    
    result.append("\nJANGAN share hasil ni. Hapus fail selepas guna.")
    
    
    save_result("\n".join(result), domain)
    
    input("\nTekan ENTER untuk keluar...")
    sys.exit(0)

if __name__ == "__main__":
    main()
