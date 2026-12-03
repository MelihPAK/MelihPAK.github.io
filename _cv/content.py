"""CV content. Edit here, then run: python3 _cv/build_cv.py"""

CV = {
    "EN": {
        "header": {
            "title": "Computer Engineering Student | Computer Vision & Machine Learning",
            "location": "Kocaeli, Turkey (Open to Remote / Relocation)",
        },
        "sections": {
            "summary": "PROFESSIONAL SUMMARY", "skills": "TECHNICAL SKILLS",
            "experience": "WORK EXPERIENCE", "projects": "PROJECTS",
            "education": "EDUCATION", "certifications": "CERTIFICATIONS",
        },
        "summary": (
            "Final-year Computer Engineering student at Kocaeli University with hands-on experience in "
            "Computer Vision and Machine Learning. Applied deep learning (PyTorch, Vision Transformer, YOLO) "
            "to image classification and object detection problems, with statistical model evaluation "
            "(accuracy, precision, recall, F1-score, mAP, ROUGE). Built a leak-free evaluation pipeline and "
            "ONNX deployment for a UAV wildfire detector, and a hybrid-search RAG system with cited LLM answers "
            "for maritime shipping documents. Strong foundation in algorithms and data structures, with "
            "practical experience in Agile/Scrum teams."
        ),
        "skills": [
            ("Computer Vision & ML", "PyTorch, YOLO, Vision Transformer (ViT), DINOv2, OpenCV, CVAT, "
                                     "Model Evaluation (Precision, Recall, F1-Score, mAP)"),
            ("LLMs & Retrieval", "RAG, Hybrid Search (BM25 + Embeddings, RRF), Qdrant, Docling, Claude API, FastAPI"),
            ("Deployment", "ONNX Runtime, Docker"),
            ("Programming Languages", "Python (advanced), JavaScript (intermediate), Java, SQL, C/C++ (foundational)"),
            ("Data", "NumPy, Pandas, NLTK, NetworkX, PostgreSQL"),
            ("Tools", "Git, Linux CLI, Jira, Agile/Scrum"),
        ],
        "experience": [
            {"title": "Intern | Soylu Bilim & Teknoloji", "date": "Sep 2026 – Present"},
            {
                "title": "Intern | Rasyotek Human Resources Informatics Inc. (Remote)",
                "date": "Jun 2026 – Jul 2026",
                "tech": "Technologies: Agile/Scrum, Jira, SDLC, B2B/B2C Requirement Analysis",
                "bullets": [
                    "Developed features for an enterprise Human Resources (HR) software product within an "
                    "Agile/Scrum team; tracked tasks through the Software Development Life Cycle (SDLC) using Jira.",
                    "Analyzed Business-to-Consumer (B2C) and Business-to-Business (B2B) business models to define "
                    "software requirements for two distinct customer segments.",
                ],
            },
            {
                "title": "Intern – Image Processing / Computer Vision | Ordulu Teknoloji, Ankara",
                "date": "Jul 2025 – Sep 2025",
                "tech": "Technologies: Python, OpenCV, YOLO, CVAT, NumPy, Pandas, Linux CLI",
                "bullets": [
                    "Contributed to the development of a real-time image processing pipeline for airport camera "
                    "systems using Python, OpenCV, and a pretrained YOLO model; implemented image preprocessing, "
                    "filtering, and object detection modules.",
                    "Used CVAT to label and annotate image data for model training and evaluation; supported data "
                    "processing with NumPy and Pandas, analyzing footage frame-by-frame.",
                    "Evaluated model outputs in the ~80–90% accuracy range using precision and F1-score metrics, "
                    "and reported misdetections; collaborated with the team to propose improvements and support "
                    "algorithm tuning.",
                    "Performed basic development and file/process management in a Linux CLI environment.",
                ],
            },
        ],
        "projects": [
            {
                "title": "Ro-Ro Document Q&A – Hybrid-Search RAG System",
                "link": ("Case study", "https://melihpak.me/roro.html"),
                "tech": "Technologies: Python, FastAPI, Docling, Qdrant, multilingual-e5, BM25, Claude API, "
                        "SQLAlchemy, Docker",
                "bullets": [
                    "Built a RAG system that answers Turkish and English questions over scanned Ro-Ro manifests, "
                    "bills of lading and dangerous goods declarations, citing the page and position behind every "
                    "fact; hybrid retrieval fuses e5 embeddings with Turkish-stemmed BM25 via RRF in Qdrant, so "
                    "exact codes (plates, VINs, UN/HS) match.",
                    "Generated grounded answers with the Claude API and JSON-schema structured output; added "
                    "team-level data isolation, Argon2id auth and audit logging; shipped a one-command on-premise "
                    "Docker deployment with 150+ automated tests.",
                ],
            },
            {
                "title": "Wildfire & Smoke Detection from UAV Imagery",
                "link": ("GitHub repository", "https://github.com/MelihPAK/wildfire-uav-detection"),
                "tech": "Technologies: Python, YOLO11, DINOv2, ONNX Runtime, OpenCV, PyTorch, Google Colab",
                "bullets": [
                    "Found that 93% of the official FASDD_UAV test images (3,894 of 4,181) had a near-duplicate "
                    "in train/val; rebuilt a leak-free, scene-level split with pHash + DINOv2 similarity graphs "
                    "and a data-driven threshold, and held out an entire fire event (Heinola) for testing only.",
                    "Ran six controlled YOLO11 experiments; diagnosed scene memorization (fire mAP50 0.85 on train "
                    "vs 0.35 on val) and fixed it with augmentation and de-duplicated extra data, raising test "
                    "mAP50 from 0.47 to 0.56 and fire-frame detection from 78% to 90%.",
                    "On the unseen fire, the model finds smoke in 94% of frames with 0% false alarms "
                    "(baseline: 12% false alarms).",
                    "Deployed with ONNX Runtime only (~32 ms per frame on CPU) and a 3-of-5-frame temporal alarm "
                    "filter; verified box-for-box against Ultralytics inference with a unit test.",
                ],
            },
            {
                "title": "MultiZoo Image Classification",
                "tech": "Technologies: Python, PyTorch, Vision Transformer (ViT), Data Augmentation, CUDA",
                "bullets": [
                    "Reviewed Vision Transformer (ViT) literature and technical documentation to inform "
                    "architecture selection, then trained a ViT-based model from scratch on a multi-class image "
                    "dataset covering 20+ animal classes.",
                    "Prevented overfitting through hyperparameter optimization (batch size, learning rate, "
                    "dropout), EarlyStopping, and data augmentation, achieving ~90%+ accuracy; delivered a live "
                    "inference interface with accuracy, precision, recall, and F1-score reporting.",
                ],
            },
            {
                "title": "Graph-Based Text Summarization System",
                "tech": "Technologies: Python, NetworkX, NLTK, TF-IDF, Cosine Similarity",
                "bullets": [
                    "Converted source documents into sentence graphs and implemented extractive summarization "
                    "using cosine similarity and a 5-parameter scoring algorithm (named entities, numerical data, "
                    "node connectivity, title words, TF-IDF); validated output quality with ROUGE metrics.",
                ],
            },
            {
                "title": "Kelime Mayınları – Mobile Word Game",
                "tech": "Technologies: Mobile SDK, Client-Server Architecture, Real-time Sync",
                "bullets": [
                    "Built a two-player mobile word game with real-time synchronization over a client-server "
                    "architecture; created a 15x15 dynamic game board, Scrabble-style scoring, and a custom word "
                    "validation engine.",
                ],
            },
            {
                "title": "Course Registration Matching System",
                "tech": "Technologies: Python, PostgreSQL, Tesseract OCR, Custom Matching Algorithm",
                "bullets": [
                    "Designed a normalized database and used OCR to parse transcript documents and import student "
                    "data; built a role-based application featuring weighted student scoring formulas and a "
                    "3-stage automated assignment algorithm.",
                ],
            },
        ],
        "education": {
            "title": "Bachelor's Degree in Computer Engineering | Kocaeli University",
            "date": "2019 – Expected 2027",
            "bullets": [
                "Relevant coursework: Object-Oriented Programming, Data Structures and Algorithms, Artificial "
                "Intelligence, Algorithm Analysis, Mathematics for Robotics (3D geometry and coordinate "
                "transformations).",
            ],
        },
        "certifications": [
            "Altın Kariyer Akademi – Artificial Intelligence Training",
            "Claude AI (Anthropic) – AI-Assisted Development and Prompt Engineering",
        ],
    },
    "TR": {
        "header": {
            "title": "Bilgisayar Mühendisliği Öğrencisi | Bilgisayarlı Görü & Makine Öğrenmesi",
            "location": "Kocaeli, Türkiye (Uzaktan çalışmaya / taşınmaya açık)",
        },
        "sections": {
            "summary": "PROFESYONEL ÖZET", "skills": "TEKNİK YETENEKLER",
            "experience": "İŞ DENEYİMİ", "projects": "PROJELER",
            "education": "EĞİTİM", "certifications": "SERTİFİKALAR",
        },
        "summary": (
            "Kocaeli Üniversitesi Bilgisayar Mühendisliği son sınıf öğrencisi; Bilgisayarlı Görü ve Makine "
            "Öğrenmesi alanlarında uygulamalı deneyim sahibi. Derin öğrenmeyi (PyTorch, Vision Transformer, YOLO) "
            "görüntü sınıflandırma ve nesne tespiti problemlerine uyguladı; modelleri istatistiksel metriklerle "
            "(accuracy, precision, recall, F1-score, mAP, ROUGE) değerlendirdi. Drone tabanlı bir orman yangını "
            "tespit modeli için veri sızıntısı olmayan bir değerlendirme hattı ve ONNX dağıtımı geliştirdi; "
            "denizcilik belgeleri için kaynaklı LLM cevapları üreten hibrit aramalı bir RAG sistemi kurdu. "
            "Algoritmalar ve veri yapılarında güçlü temel; Agile/Scrum ekiplerinde pratik deneyim."
        ),
        "skills": [
            ("Bilgisayarlı Görü & ML", "PyTorch, YOLO, Vision Transformer (ViT), DINOv2, OpenCV, CVAT, "
                                       "Model Değerlendirme (Precision, Recall, F1-Score, mAP)"),
            ("LLM & Bilgi Erişimi", "RAG, Hibrit Arama (BM25 + Gömmeler, RRF), Qdrant, Docling, Claude API, FastAPI"),
            ("Dağıtım", "ONNX Runtime, Docker"),
            ("Programlama Dilleri", "Python (ileri), JavaScript (orta), Java, SQL, C/C++ (temel)"),
            ("Veri", "NumPy, Pandas, NLTK, NetworkX, PostgreSQL"),
            ("Araçlar", "Git, Linux CLI, Jira, Agile/Scrum"),
        ],
        "experience": [
            {"title": "Stajyer | Soylu Bilim & Teknoloji", "date": "Eyl 2026 – Devam ediyor"},
            {
                "title": "Stajyer | Rasyotek İnsan Kaynakları Bilişim A.Ş. (Uzaktan)",
                "date": "Haz 2026 – Tem 2026",
                "tech": "Teknolojiler: Agile/Scrum, Jira, SDLC, B2B/B2C Gereksinim Analizi",
                "bullets": [
                    "Agile/Scrum ekibi içinde kurumsal bir İnsan Kaynakları (İK) yazılımı için özellikler "
                    "geliştirdi; görevleri Jira üzerinden Yazılım Geliştirme Yaşam Döngüsü (SDLC) boyunca takip etti.",
                    "İki farklı müşteri segmenti için yazılım gereksinimlerini belirlemek amacıyla B2C ve B2B iş "
                    "modellerini analiz etti.",
                ],
            },
            {
                "title": "Stajyer – Görüntü İşleme / Bilgisayarlı Görü | Ordulu Teknoloji, Ankara",
                "date": "Tem 2025 – Eyl 2025",
                "tech": "Teknolojiler: Python, OpenCV, YOLO, CVAT, NumPy, Pandas, Linux CLI",
                "bullets": [
                    "Havalimanı kamera sistemleri için Python, OpenCV ve önceden eğitilmiş bir YOLO modeliyle "
                    "gerçek zamanlı bir görüntü işleme hattının geliştirilmesine katkı verdi; ön işleme, filtreleme "
                    "ve nesne tespiti modüllerini uyguladı.",
                    "Model eğitimi ve değerlendirmesi için görüntü verisini CVAT ile etiketledi; NumPy ve Pandas ile "
                    "veri işlemeye destek olarak görüntüleri kare kare analiz etti.",
                    "Model çıktılarını ~%80–90 doğruluk aralığında precision ve F1-score metrikleriyle "
                    "değerlendirip hatalı tespitleri raporladı; iyileştirme önerileri ve algoritma ayarı için "
                    "ekiple birlikte çalıştı.",
                    "Linux CLI ortamında temel geliştirme ve dosya/süreç yönetimi yaptı.",
                ],
            },
        ],
        "projects": [
            {
                "title": "Ro-Ro Belge Soru-Cevap – Hibrit Aramalı RAG Sistemi",
                "link": ("Vaka çalışması", "https://melihpak.me/roro.html"),
                "tech": "Teknolojiler: Python, FastAPI, Docling, Qdrant, multilingual-e5, BM25, Claude API, "
                        "SQLAlchemy, Docker",
                "bullets": [
                    "Taranmış Ro-Ro manifestoları, konşimentolar ve tehlikeli madde beyanları üzerinde Türkçe ve "
                    "İngilizce soruları her bilginin sayfasını ve konumunu göstererek cevaplayan bir RAG sistemi "
                    "geliştirdi; e5 gömmelerini Türkçe kök bulmalı BM25 ile Qdrant'ta RRF ile birleştiren hibrit "
                    "arama, plaka, şasi, UN ve GTİP kodlarını birebir buluyor.",
                    "Claude API ve JSON şemalı yapılandırılmış çıktıyla kaynaklı cevaplar üretti; ekip bazlı veri "
                    "izolasyonu, Argon2id kimlik doğrulama ve işlem kaydı ekledi; tek komutla kurulan Docker paketi "
                    "ve 150+ otomatik testle teslim etti.",
                ],
            },
            {
                "title": "Drone Görüntülerinden Orman Yangını ve Duman Tespiti",
                "link": ("GitHub reposu", "https://github.com/MelihPAK/wildfire-uav-detection"),
                "tech": "Teknolojiler: Python, YOLO11, DINOv2, ONNX Runtime, OpenCV, PyTorch, Google Colab",
                "bullets": [
                    "Resmi FASDD_UAV test görüntülerinin %93'ünün (4.181'de 3.894) eğitim/doğrulama setinde "
                    "neredeyse aynı bir kopyası olduğunu tespit etti; pHash + DINOv2 benzerlik graflarıyla ve "
                    "veriye dayalı bir eşikle sızıntısız, sahne bazlı yeni bir bölme kurdu ve bir yangın olayını "
                    "(Heinola) tamamen test için ayırdı.",
                    "Altı kontrollü YOLO11 deneyi yürüttü; sahne ezberini teşhis etti (ateş mAP50: eğitimde 0.85, "
                    "doğrulamada 0.35) ve veri artırma ile kopyaları ayıklanmış ek veriyle giderdi; test mAP50 "
                    "0.47'den 0.56'ya, ateş içeren karelerin tespiti %78'den %90'a çıktı.",
                    "Modelin hiç görmediği yangında dumanı karelerin %94'ünde, %0 yanlış alarmla buluyor "
                    "(baz model: %12 yanlış alarm).",
                    "Modeli yalnızca ONNX Runtime ile (CPU'da kare başına ~32 ms) ve 5 karenin 3'ü kuralına dayalı "
                    "zamansal bir alarm filtresiyle dağıttı; birim testiyle Ultralytics çıkarımıyla kutu kutu aynı "
                    "sonucu verdiğini doğruladı.",
                ],
            },
            {
                "title": "MultiZoo Görüntü Sınıflandırma",
                "tech": "Teknolojiler: Python, PyTorch, Vision Transformer (ViT), Veri Artırma, CUDA",
                "bullets": [
                    "Mimari seçimine yön vermek için Vision Transformer (ViT) literatürünü ve teknik dokümantasyonu "
                    "inceledi; ardından 20'den fazla hayvan sınıfı içeren çok sınıflı bir veri setinde ViT tabanlı "
                    "bir modeli sıfırdan eğitti.",
                    "Hiperparametre optimizasyonu (batch size, öğrenme oranı, dropout), EarlyStopping ve veri "
                    "artırma ile aşırı öğrenmeyi önleyerek ~%90+ doğruluğa ulaştı; accuracy, precision, recall ve "
                    "F1-score raporlayan canlı bir çıkarım arayüzü geliştirdi.",
                ],
            },
            {
                "title": "Graf Tabanlı Metin Özetleme Sistemi",
                "tech": "Teknolojiler: Python, NetworkX, NLTK, TF-IDF, Kosinüs Benzerliği",
                "bullets": [
                    "Kaynak belgeleri cümle graflarına dönüştürdü; kosinüs benzerliği ve 5 parametreli bir puanlama "
                    "algoritmasıyla (özel isimler, sayısal veri, düğüm bağlantısı, başlık kelimeleri, TF-IDF) "
                    "çıkarımsal özetleme uyguladı; çıktı kalitesini ROUGE metrikleriyle doğruladı.",
                ],
            },
            {
                "title": "Kelime Mayınları – Mobil Kelime Oyunu",
                "tech": "Teknolojiler: Mobil SDK, İstemci-Sunucu Mimarisi, Gerçek Zamanlı Senkronizasyon",
                "bullets": [
                    "İstemci-sunucu mimarisi üzerinde gerçek zamanlı senkronizasyonlu, iki oyunculu bir mobil "
                    "kelime oyunu geliştirdi; 15x15 dinamik oyun tahtası, Scrabble tarzı puanlama ve özel bir "
                    "kelime doğrulama motoru oluşturdu.",
                ],
            },
            {
                "title": "Ders Kayıt Eşleştirme Sistemi",
                "tech": "Teknolojiler: Python, PostgreSQL, Tesseract OCR, Özel Eşleştirme Algoritması",
                "bullets": [
                    "Normalize bir veritabanı tasarladı ve transkript belgelerini OCR ile okuyarak öğrenci "
                    "verilerini aktardı; ağırlıklı öğrenci puanlama formülleri ve 3 aşamalı otomatik atama "
                    "algoritması içeren rol tabanlı bir uygulama geliştirdi.",
                ],
            },
        ],
        "education": {
            "title": "Bilgisayar Mühendisliği Lisans | Kocaeli Üniversitesi",
            "date": "2019 – 2027 (beklenen)",
            "bullets": [
                "İlgili dersler: Nesne Yönelimli Programlama, Veri Yapıları ve Algoritmalar, Yapay Zekâ, "
                "Algoritma Analizi, Robotik için Matematik (3B geometri ve koordinat dönüşümleri).",
            ],
        },
        "certifications": [
            "Altın Kariyer Akademi – Yapay Zekâ Eğitimi",
            "Claude AI (Anthropic) – Yapay Zekâ Destekli Geliştirme ve Prompt Mühendisliği",
        ],
    },
}
