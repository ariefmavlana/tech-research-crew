import sys
import time
from pathlib import Path
from src.crew import build_tech_research_crew


def save_output(topic: str, result: str) -> Path:
    """Simpan output ke file markdown."""
    # Buat nama file dari topik (hapus karakter spesial)
    safe_name = "".join(c if c.isalnum() or c in " -_" else "_" for c in topic)
    safe_name = safe_name.strip().replace(" ", "_")[:50]
    
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"research_{safe_name}_{timestamp}.md"
    
    content = f"""# Laporan Riset: {topic}
*Dibuat pada: {time.strftime("%d %B %Y, %H:%M")}*
*Dibuat menggunakan: Tech Research Crew (CrewAI + NVIDIA NIM)*

---

{result}
"""
    output_file.write_text(content, encoding="utf-8")
    return output_file


def main():
    print("\n" + "="*60)
    print("   TECH RESEARCH CREW")
    print("   Powered by CrewAI + NVIDIA NIM")
    print("="*60 + "\n")
    
    # Minta input dari user
    if len(sys.argv) > 1:
        # Bisa juga dijalankan dengan argumen: python main.py "topik saya"
        topic = " ".join(sys.argv[1:])
    else:
        topic = input("Masukkan topik yang ingin diriset:\n> ").strip()
    
    if not topic:
        print("Error: topik tidak boleh kosong.")
        sys.exit(1)
    
    print(f"\n[*] Topik: {topic}")
    print("[*] Membangun crew...")
    print("[*] Mulai proses riset. Ini mungkin memakan waktu 1-3 menit.\n")
    print("-"*60 + "\n")
    
    # Bangun dan jalankan crew
    start_time = time.time()
    
    crew = build_tech_research_crew(topic)
    result = crew.kickoff()
    
    elapsed = time.time() - start_time
    
    # Tampilkan dan simpan hasil
    print("\n" + "="*60)
    print("HASIL RISET")
    print("="*60 + "\n")
    print(str(result))
    
    # Simpan ke file
    output_file = save_output(topic, str(result))
    
    print("\n" + "-"*60)
    print(f"[+] Selesai dalam {elapsed:.1f} detik")
    print(f"[+] Output disimpan ke: {output_file}")
    print("-"*60 + "\n")


if __name__ == "__main__":
    main()