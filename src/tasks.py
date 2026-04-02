from crewai import Task
from crewai import Agent

def create_research_task(agent: Agent, topic: str) -> Task:
    """
    Task pertama: penelitian mendalam tentang topik.
    
    Task ini menghasilkan fondasi pengetahuan yang akan digunakan
    oleh dua task berikutnya.
    """
    return Task(
        description=f"""
        Lakukan penelitian mendalam tentang topik berikut: **{topic}**
        
        Kamu harus mencakup semua aspek berikut:
        
        1. **Definisi dan konsep inti**
           - Apa itu {topic}?
           - Masalah apa yang dirancang untuk diselesaikan?
           - Konsep-konsep fundamental yang perlu dipahami
        
        2. **Cara kerja (mekanisme internal)**
           - Bagaimana teknologi/konsep ini bekerja di balik layar?
           - Komponen-komponen utamanya
           - Alur kerja atau proses yang terlibat
        
        3. **Konteks dan sejarah**
           - Kapan dan mengapa ini dikembangkan?
           - Siapa yang mengembangkannya?
           - Bagaimana perkembangannya hingga saat ini?
        
        4. **Contoh nyata**
           - Berikan minimal 3 contoh penggunaan konkret
           - Jika memungkinkan, sertakan contoh kode sederhana (pseudocode boleh)
        
        5. **Ekosistem**
           - Tools, library, atau framework yang berkaitan
           - Komunitas dan resources belajar yang tersedia
        
        Tulis semua dalam Bahasa Indonesia. Gunakan bahasa yang akurat namun tetap
        mudah dipahami oleh developer dengan pengalaman Python dasar.
        """,
        expected_output="""
        Laporan penelitian terstruktur dalam Bahasa Indonesia yang mencakup:
        - Definisi lengkap dan konsep inti (minimal 2 paragraf)
        - Penjelasan mekanisme cara kerja (minimal 3 paragraf)
        - Konteks sejarah dan perkembangan (1-2 paragraf)
        - Minimal 3 contoh penggunaan nyata dengan deskripsi jelas
        - Daftar ekosistem tools/library yang relevan
        
        Total panjang: 600-900 kata. Format menggunakan heading yang jelas.
        """,
        agent=agent,
    )
    
def create_summary_task(agent: Agent, research_task: Task) -> Task:
    """
    Task kedua: merangkum hasil riset.
    
    Perhatikan parameter 'context' — ini yang memungkinkan agent
    membaca output dari task sebelumnya.
    """
    return Task(
        description="""
        Berdasarkan hasil penelitian yang sudah ada, buat ringkasan terstruktur
        yang mudah dipahami dan bisa dijadikan referensi cepat.
        
        Ringkasan harus mengikuti format ini dengan tepat:
        
        ## Ringkasan Eksekutif (2-3 kalimat)
        Jelaskan esensinya dalam kalimat yang bisa dipahami seseorang
        yang belum pernah dengar topik ini.
        
        ## Konsep Kunci (5-7 poin)
        Setiap poin: satu kalimat pendek + satu kalimat penjelasan.
        
        ## Cara Kerja (diagram teks atau numbered steps)
        Jelaskan mekanisme kerja dalam 5-8 langkah yang berurutan dan logis.
        
        ## Contoh Penggunaan (3 contoh)
        Format: Skenario → Mengapa teknologi ini cocok → Hasil yang diharapkan
        
        ## Analogi Sederhana
        Jelaskan konsep ini menggunakan analogi kehidupan sehari-hari
        yang mudah dimengerti oleh siapa saja.
        
        Tulis dalam Bahasa Indonesia. Prioritaskan kejelasan di atas kelengkapan.
        """,
        expected_output="""
        Ringkasan terstruktur dalam Bahasa Indonesia dengan semua section yang diminta:
        - Ringkasan Eksekutif (2-3 kalimat, padat)
        - 5-7 Konsep Kunci (format: nama konsep → penjelasan singkat)
        - Cara Kerja dalam langkah-langkah numbered
        - 3 Contoh Penggunaan (format skenario yang jelas)
        - 1 Analogi yang tepat dan mudah diingat
        
        Total panjang: 400-600 kata. Bisa langsung dijadikan cheat sheet.
        """,
        agent=agent,
        context=[research_task],  # <-- Summarizer membaca output Researcher
    )


def create_insight_task(agent: Agent, research_task: Task, summary_task: Task) -> Task:
    """
    Task ketiga: ekstraksi insight strategis.
    
    Agent ini membaca KEDUA output sebelumnya untuk analisis yang lebih kaya.
    """
    return Task(
        description="""
        Berdasarkan penelitian dan ringkasan yang sudah ada, berikan analisis
        strategis dari perspektif seorang developer yang ingin memutuskan
        apakah perlu mempelajari atau menggunakan teknologi ini.
        
        Analisis harus mencakup:
        
        ## Kapan Harus Digunakan
        - Skenario spesifik di mana teknologi ini adalah pilihan terbaik
        - Tanda-tanda bahwa sebuah proyek akan benefit dari teknologi ini
        - Skala proyek yang cocok (personal project? startup? enterprise?)
        
        ## Kapan TIDAK Harus Digunakan
        - Skenario di mana teknologi ini over-engineering atau tidak tepat
        - Trade-off yang sering diabaikan pemula
        - Red flags yang menandakan pilihan teknologi yang salah
        
        ## Kelebihan vs Kekurangan
        Format tabel atau bullet yang seimbang — jangan bias.
        
        ## Alternatif yang Perlu Dipertimbangkan
        - Minimal 3 alternatif dengan perbandingan singkat
        - Kapan alternatif tersebut lebih baik?
        
        ## Roadmap Belajar (untuk pemula)
        - Prasyarat yang perlu dikuasai dulu
        - Urutan topik yang disarankan (5-7 langkah)
        - Resources terbaik untuk belajar
        
        ## Prediksi Relevansi
        Apakah teknologi ini worth dipelajari? Seberapa lama akan relevan?
        Berikan pendapat jujur disertai alasan.
        
        Tulis dalam Bahasa Indonesia. Jadilah jujur — termasuk soal kekurangan.
        """,
        expected_output="""
        Analisis strategis komprehensif dalam Bahasa Indonesia mencakup:
        - Panduan kapan harus dan tidak harus digunakan (konkret, bukan abstrak)
        - Tabel atau daftar kelebihan vs kekurangan yang seimbang
        - Minimal 3 alternatif dengan perbandingan objektif
        - Roadmap belajar 5-7 langkah yang actionable
        - Penilaian relevansi jangka panjang yang jujur
        
        Total panjang: 500-700 kata. Nada: mentor yang jujur, bukan sales pitch.
        """,
        agent=agent,
        context=[research_task, summary_task],  # <-- membaca dua output sebelumnya
    )