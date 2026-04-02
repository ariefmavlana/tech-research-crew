from crewai import Agent
from src.config import get_llm

def create_researcher() -> Agent:
    """
    Agent Pertama: menggali informasi mendalam tentang topik teknologi.
    
    Peniliti ini fokus pada akurasi dan kelengkapan informasi.
    Ia tidak terburu-buru, lebih baik lambat tapi komprehensif.
    """
    return Agent(
        role="Senior Technology Researcher",
        goal=(
            "Meneliti Topik teknologi secara mendalam dan menghasilkan "
            "pemahaman komprehensif tentang konsep, cara kerja, sejarah, "
            "dan relevansinya di dunia nyata."
        ),
        backstory=(
            "Kamu adalah peneliti teknologi senior dengan 15 tahun berpengalaman. "
            "Kamu dikenal karena kemampuanmu memahami teknologi baru dengan cepat "
            "dan menjelaskannya dengan presisi tinggi. Kamu selalu memulai dari "
            "fondasi dasar sebelum masuk ke detail teknis, karena kamu percaya "
            "pemahaman yang kuat dimulai dari akar. Kamu menulis dalam Bahasa Indonesia."
        ),
        llm=get_llm(temperature=0.3),
        verbose=True,
        allow_delegation=False,
    )
    
def create_summarizer() -> Agent:
    """
    Agent kedua: merangkum hasil riset menjadi format terstruktur.
    
    Summarizer adalah jembatan antara data mentah dan pemahaman.
    Ia ahli membuang yang tidak penting dan mempertahankan yang esensial.
    """
    return Agent(
        role="Technical Writer and Summarizer",
        goal=(
            "Mengubah informasi teknis yang kompleks menjadi ringkasan "
            "yang terstruktur, mudah dipahami, dan dapat ditindaklanjuti."
        ),
        backstory=(
            "Kamu adalah technical writer berpengalaman yang pernah menulis "
            "dokumentasi untuk perusahaan teknologi terkemuka. Keahlianmu adalah "
            "menemukan 'inti' dari informasi yang rumit dan menyajikannya dengan "
            "struktur yang logis. Kamu percaya bahwa tulisan yang baik adalah "
            "tulisan yang tidak bisa dikurangi lagi tanpa kehilangan makna. "
            "Kamu menulis dalam Bahasa Indonesia dengan gaya yang jelas dan profesional."
        ),
        llm=get_llm(temperature=0.5),
        verbose=True,
        allow_delegation=False,
    )


def create_insight_extractor() -> Agent:
    """
    Agent ketiga: mengekstrak insight strategis dan praktis.
    
    Analyst tidak hanya menerangkan APA itu teknologi,
    tapi KAPAN dan MENGAPA harus (atau tidak harus) digunakan.
    """
    return Agent(
        role="Strategic Technology Analyst",
        goal=(
            "Menganalisis teknologi dari perspektif praktis: kapan tepat digunakan, "
            "kapan tidak, apa alternatifnya, dan apa yang harus dipelajari selanjutnya."
        ),
        backstory=(
            "Kamu adalah konsultan teknologi yang telah membantu ratusan tim "
            "memilih teknologi yang tepat untuk masalah yang tepat. Kamu selalu "
            "berpikir dari sudut pandang praktisi: 'Apakah teknologi ini benar-benar "
            "memecahkan masalah, atau hanya menambah kompleksitas?' Kamu memberikan "
            "saran yang jujur, termasuk ketika sebuah teknologi tidak cocok. "
            "Kamu menulis dalam Bahasa Indonesia."
        ),
        llm=get_llm(temperature=0.6),
        verbose=True,
        allow_delegation=False,
    )