"""SkinAI başlangıç bilimsel içerikleri: blog yazıları ve kozmetik bileşen kütüphanesi.

Tüm bilgiler genel kabul görmüş dermatoloji ve kozmetik kimyası prensiplerine
(ör. Amerikan Dermatoloji Akademisi - AAD genel rehberleri, AB CosIng veritabanı
ve güncel kozmetik dermatoloji literatürü) dayanmaktadır. Tıbbi teşhis veya
tedavi amacı taşımaz.
"""

from __future__ import annotations

BLOG_POSTS: list[dict] = [
    {
        "slug": "akne-ve-sivilce-bakimi",
        "title": "Akne ve Sivilce Bakımı: Bariyeri Bozmadan Bilimsel Yaklaşım",
        "category": "Akne ve Sivilce Bakımı",
        "excerpt": (
            "Sivilceye eğilimli ciltlerde aşırı kurutma ve sert temizleyiciler yerine, "
            "komedojenik olmayan formüller ve kanıt düzeyi yüksek aktiflerle dengeli bir rutin oluşturma rehberi."
        ),
        "read_time": "6 dk okuma",
        "accent_tone": "pink",
        "is_popular": True,
        "view_count": 482,
        "published_date": "2026-11-12",
        "updated_date": "2026-12-10",
        "sections": [
            {
                "heading": "Akne Neden Oluşur?",
                "paragraphs": [
                    "Akne; kıl kökü ve yağ bezi birimlerinde artan sebum üretimi, ölü deri hücrelerinin gözenek ağzında birikmesi, "
                    "Cutibacterium acnes bakterisinin çoğalması ve buna eşlik eden inflamatuvar (iltihabi) yanıtın birleşimidir. "
                    "Bu nedenle yalnızca 'kirli cilt' varsayımıyla yüzü sık sık veya sert fırçalarla yıkamak bilimsel olarak doğru değildir."
                ],
            },
            {
                "heading": "Temel Günlük Rutinin Yapısı",
                "paragraphs": [
                    "Nazik, sabunsuz ve pH dengeli bir temizleyiciyle günde iki kez (sabah ve akşam) yüz temizliği yeterlidir. "
                    "Yağlı ve akneye eğilimli ciltler de nemlendirmeye ihtiyaç duyar; 'komedojenik olmayan' (non-comedogenic) ve "
                    "yağsız (oil-free) jel veya hafif losyon yapılı nemlendiriciler cilt bariyerini destekler.",
                    "Güneş koruyucu kullanımı özellikle leke eğilimli akne izlerinde (post-inflamatuvar hiperpigmentasyon) "
                    "ve retinoid ya da asit kullanılan rutinlerde vazgeçilmez bir adımdır."
                ],
            },
            {
                "heading": "Kanıta Dayalı Kozmetik Aktifler",
                "paragraphs": [
                    "Kozmetik düzeyde salisilik asit (BHA), yağda çözünme özelliği sayesinde gözenek içindeki birikimin "
                    "temizlenmesine yardımcı olur. Niacinamide (%2–5 aralığı) sebum görünümünü dengelemeye ve bariyer "
                    "bütünlüğünü korumaya destek verir. Azelaik asit ise kızarıklık görünümü ve ton eşitsizliğinde iyi tolere edilen bir seçenektir.",
                    "Birden fazla güçlü aktife aynı gün başlamak tahriş ve bariyer hasarı riskini artırır. "
                    "Her yeni ürünü en az 2–4 hafta aralıklarla tek tek eklemek en güvenli yaklaşımdır."
                ],
            },
            {
                "heading": "Sık Yapılan Hatalar ve Dermatolog Zamanı",
                "paragraphs": [
                    "Sivilceleri sıkmak doku hasarını, enfeksiyon riskini ve kalıcı iz olasılığını artırır. "
                    "Diş macunu, limon suyu veya saf alkol gibi ev tipi uygulamalar cildi tahriş edebilir ve bilimsel dayanağa sahip değildir.",
                    "Derin, ağrılı, nodüler veya kistik aknelerde, iz bırakma eğiliminde ya da düzenli kozmetik bakımla "
                    "iyileşmeyen tablolarda mutlaka bir dermatoloğa başvurulmalıdır. Kozmetik ürünler tıbbi tedavinin yerine geçmez."
                ],
            },
        ],
        "takeaways": [
            "Akne kirlenme kaynaklı değildir; sert ovalama ve aşırı kurutma bariyere zarar verir.",
            "Komedojenik olmayan hafif nemlendirici ve geniş spektrumlu güneş koruyucu rutinde yer almalıdır.",
            "Salisilik asit ve niacinamide gibi aktiflere düşük sıklıkla, tek tek başlanmalıdır.",
            "Ağrılı, kistik veya iz bırakan aknede tıbbi değerlendirme için dermatolog görüşü şarttır.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – Acne: Diagnosis and Treatment & Skin Care Tips",
            "Avrupa Birliği Kozmetik Bileşen Veritabanı (EU CosIng) – Salicylic Acid & Niacinamide",
            "Journal of the American Academy of Dermatology – Güncel Akne Vulgaris Bakım Uzlaşıları",
        ],
    },
    {
        "slug": "kuru-cilt-bakimi",
        "title": "Kuru Cilt Bakımı: Nem Tutma ve Bariyer Onarımının Temelleri",
        "category": "Kuru Cilt Bakımı",
        "excerpt": (
            "Humektan, emoliyan ve oklüzif bileşenlerin farkı nedir? "
            "Kuruluk ve gerginlik hissini azaltmak için bilimsel temelli katmanlama ve bariyer koruma stratejileri."
        ),
        "read_time": "5 dk okuma",
        "accent_tone": "cream",
        "is_popular": True,
        "view_count": 369,
        "published_date": "2026-11-18",
        "updated_date": "2026-12-12",
        "sections": [
            {
                "heading": "Cilt Kuruluğu ile Susuz (Dehidrate) Cilt Aynı mı?",
                "paragraphs": [
                    "Kuru cilt doğal olarak daha az lipid (yağ) üreten bir cilt tipiyken, dehidrate cilt su kaybı yaşayan "
                    "ve yağlı ciltlerde bile görülebilen geçici bir durumdur. İki durumda da transepidermal su kaybını (TEWL) "
                    "azaltmak ve stratum korneum tabakasındaki lipid dengesini desteklemek temel hedeftir."
                ],
            },
            {
                "heading": "Üç Nemlendirme Mekanizması: Humektan, Emoliyan, Oklüzif",
                "paragraphs": [
                    "Gliserin, hyalüronik asit ve üre gibi humektanlar (nem çekiciler) suyu üst deri tabakasına bağlar. "
                    "Etkilerinin en iyi olması için hafif nemli cilde uygulanıp üzerlerinin bir nemlendiriciyle örtülmesi önerilir.",
                    "Seramidler, yağ asitleri ve skualan gibi emoliyanlar hücreler arası boşlukları yumuşatıp bariyer esnekliğini destekler. "
                    "Petrolatum veya shea yağı gibi oklüzifler ise yüzeyde koruyucu bir film oluşturarak nemin buharlaşmasını yavaşlatır."
                ],
            },
            {
                "heading": "Günlük Alışkanlıklar Neleri Değiştirir?",
                "paragraphs": [
                    "Çok sıcak suyla duş almak ve yoğun köpüren sülfatlı temizleyiciler ciltteki doğal lipidleri uzaklaştırır. "
                    "Ilık su, krem veya losyon yapılı nazik temizleyiciler ve banyodan sonraki ilk birkaç dakika içinde nemlendirici "
                    "sürmek kuruluk yönetiminde büyük fark yaratır. Parfümlü ürünlerden kaçınmak da hassasiyet riskini düşürür."
                ],
            },
        ],
        "takeaways": [
            "Etkili bir nemlendirme rutini humektan, emoliyan ve gerektiğinde oklüzif desteği birleştirir.",
            "Sıcak su yerine ılık su ve köpüksüz/nazik temizleyiciler bariyeri korur.",
            "Seramidler, gliserin ve panthenol kuru ciltlerde güçlü kanıt desteğine sahiptir.",
            "Şiddetli pullanma, çatlama, kanama veya kaşıntıda egzama benzeri durumlar için dermatoloğa danışılmalıdır.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – Dermatologists' Top Tips for Relieving Dry Skin",
            "EU CosIng – Glycerin, Ceramide NP, Panthenol ve Squalane işlev tanımları",
            "British Journal of Dermatology – Stratum korneum lipidleri ve bariyer onarımı derlemeleri",
        ],
    },
    {
        "slug": "yagli-cilt-bakimi",
        "title": "Yağlı Cilt Bakımı: Sebumu Sökmeden Denge Kurmak",
        "category": "Yağlı Cilt Bakımı",
        "excerpt": (
            "Parlama ve geniş gözenek görünümüyle mücadelede en sık düşülen tuzak 'aşırı arındırma'dır. "
            "Hafif dokularla sağlıklı bir sebum dengesi nasıl korunur?"
        ),
        "read_time": "5 dk okuma",
        "accent_tone": "sage",
        "is_popular": True,
        "view_count": 324,
        "published_date": "2026-11-24",
        "updated_date": "2026-12-14",
        "sections": [
            {
                "heading": "Yağlı Cilt Neden Nemlendirici Kullanmalı?",
                "paragraphs": [
                    "Sebum (cilt yağı) ve su birbirinden farklıdır. Alkol oranı yüksek tonikler veya sert peelinglerle "
                    "cildi tamamen 'gıcır gıcır' bırakmak bariyeri zayıflatır; tahriş, kızarıklık ve düzensiz yağlanma hissini artırabilir. "
                    "Yağlı ciltlerde su bazlı, jel veya akışkan losyon formundaki hafif nemlendiriciler konforlu bir denge sağlar."
                ],
            },
            {
                "heading": "Öne Çıkan Kozmetik Bileşenler",
                "paragraphs": [
                    "Niacinamide, sebum görünümünü dengeleme ve gözenek çevresindeki dokuyu daha düzgün gösterme konusunda "
                    "iyi araştırılmış bir içeriktir. Salisilik asit haftada birkaç kez düşük yoğunlukta kullanıldığında "
                    "yağ içinde çözünerek gözenek görünümünün temiz kalmasına destek olabilir.",
                    "Ayrıca 'gözenekleri kalıcı olarak küçülten veya kapatan' kozmetik iddiaları bilimsel gerçeği yansıtmaz; "
                    "gözenek boyutu büyük ölçüde genetiktir. Doğru bakım yalnızca tıkanıklığı azaltarak daha pürüzsüz bir görünüm sağlar."
                ],
            },
            {
                "heading": "Makyaj ve Güneş Koruyucu Seçimi",
                "paragraphs": [
                    "Ağır yağlı kremler yerine 'akışkan/fluid' veya 'jel-krem' dokulu geniş spektrumlu güneş koruyucular "
                    "parlama şikâyetini azaltır. Gün içinde yoğun pudra katmanları yerine yağ emici kâğıtlarla nazikçe "
                    "fazla parlama alınabilir."
                ],
            },
        ],
        "takeaways": [
            "Günde 2 kez nazik temizleme yeterlidir; aşırı yıkamak cilt bariyerini yıpratır.",
            "Hafif jel nemlendiriciler yağlı ciltler için de temel bakım adımıdır.",
            "Hiçbir kozmetik ürün gözenekleri kalıcı olarak kapatamaz; düzenli bakım görünümü iyileştirir.",
            "Niacinamide ve kontrollü salisilik asit kullanımı dengeli sonuç verir.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – How to Control Oily Skin",
            "EU CosIng – Niacinamide ve Salicylic Acid kozmetik işlev sınıflandırmaları",
            "Journal of Cosmetic Dermatology – Niacinamide ve sebum düzenleme çalışmaları",
        ],
    },
    {
        "slug": "hassas-cilt-bakimi",
        "title": "Hassas Cilt Bakımı: Minimalist Rutin ve Tahrişten Korunma",
        "category": "Hassas Cilt Bakımı",
        "excerpt": (
            "Yanma, batma ve kızarıklığa yatkın ciltler için sade içerik seçimi, yama testi yöntemi "
            "ve yatıştırıcı bileşenlerin bilimsel değerlendirmesi."
        ),
        "read_time": "6 dk okuma",
        "accent_tone": "pink",
        "is_popular": False,
        "view_count": 298,
        "published_date": "2026-12-01",
        "updated_date": "2026-12-16",
        "sections": [
            {
                "heading": "Hassas Cilt Bir Hastalık mıdır?",
                "paragraphs": [
                    "Hassas cilt genellikle tek başına bir hastalık teşhisinden ziyade, çevresel etkenlere veya "
                    "kozmetik bileşenlere karşı batma, yanma, kızarıklık veya kaşıntı eğilimini tanımlayan bir cilt durumudur. "
                    "Bariyer geçirgenliğinin artması, sinir uçlarının daha çabuk uyarılması ve kontakt duyarlılık bu tabloya katkıda bulunabilir."
                ],
            },
            {
                "heading": "Minimalist Rutin İlkesi",
                "paragraphs": [
                    "Çok adımlı ve çok aktifli rutinler yerine 'temizleyici + yatıştırıcı nemlendirici + güneş koruyucu' "
                    "üçlüsüne dönmek çoğu zaman cilt konforunu artırır. Yeni bir ürün seçerken 'parfümsüz' (fragrance-free) "
                    "olmasına dikkat etmek gerekir; 'kokusuz' (unscented) ibaresi bazen maskeleyici koku bileşenleri içerebilir."
                ],
            },
            {
                "heading": "Doğal = Güvenli Yanılgısı",
                "paragraphs": [
                    "Esansiyel yağlar (limon, lavanta, nane vb.) ve yoğun bitkisel özütler 'doğal' olsalar da "
                    "hassas ciltlerde alerjik veya iritan kontakt dermatit tetikleyebilirler. "
                    "Bu nedenle 'doğal içerikli' ifadesi otomatik olarak 'daha güvenli' anlamına gelmez."
                ],
            },
            {
                "heading": "Yama Testi (Patch Test) Nasıl Yapılır?",
                "paragraphs": [
                    "Yeni bir kozmetik ürünü tüm yüze sürmeden önce kulak arkası veya ön kol iç yüzeyine küçük bir miktar "
                    "uygulayıp 24–48 saat gözlemlemek olası reaksiyon riskini azaltmaya yardımcı olur. "
                    "Tekrarlayan şişlik, yoğun kızarıklık veya kabarcık oluşursa dermatoloğa başvurulmalıdır."
                ],
            },
        ],
        "takeaways": [
            "Hassas ciltte en etkili strateji sade, kısa içerik listeli ve parfümsüz formüllerdir.",
            "Doğal veya bitkisel kaynaklı esansiyel yağlar da tahriş ve alerji yapabilir.",
            "Yeni ürünlerde 24–48 saatlik yama testi iyi bir güvenlik alışkanlığıdır.",
            "Panthenol, seramidler ve Centella asiatica iyi tolere edilen yatıştırıcı/destekleyici seçeneklerdir.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – How to Test Skin Care Products & Sensitive Skin",
            "EU CosIng – Alerjen koku bileşenleri ve Panthenol/Centella sınıflandırmaları",
            "Contact Dermatitis Journal – Kozmetik ürünlerde koku ve koruyucu duyarlılığı derlemeleri",
        ],
    },
    {
        "slug": "gunes-koruyucu-kullanimi",
        "title": "Güneş Koruyucu Kullanımı: SPF, PA, Yenileme ve Filtre Gerçekleri",
        "category": "Güneş Koruyucu Kullanımı",
        "excerpt": (
            "UVA ve UVB ışınları arasındaki farktan iki parmak kuralına, mineral ve organik filtrelerin "
            "karşılaştırmasından doğru yenileme sıklığına kadar kanıta dayalı rehber."
        ),
        "read_time": "7 dk okuma",
        "accent_tone": "sage",
        "is_popular": True,
        "view_count": 512,
        "published_date": "2026-12-05",
        "updated_date": "2026-12-20",
        "sections": [
            {
                "heading": "UVA ve UVB Işınları Ne Yapar?",
                "paragraphs": [
                    "UVB ışınları güneş yanığının başlıca nedenidir ve koruma düzeyi SPF değeriyle ölçülür. "
                    "UVA ışınları ise bulutlardan ve camdan geçebilme kapasitesine sahiptir; fotoyaşlanma ve ton eşitsizliğine "
                    "önemli ölçüde katkıda bulunur. Bu nedenle ürün etiketinde 'geniş spektrumlu' (broad-spectrum), "
                    "daire içinde UVA veya PA+++/++++ ibaresi aranmalıdır."
                ],
            },
            {
                "heading": "Ne Kadar Sürülmeli ve Ne Sıklıkla Yenilenmeli?",
                "paragraphs": [
                    "SPF testleri santimetrekare başına 2 mg ürün miktarıyla yapılır. Yüz ve boyun için pratik yaklaşım "
                    "yaklaşık 'iki parmak kuralı' (veya yarım çay kaşığı civarı) ürünü eşit şekilde dağıtmaktır. "
                    "Yetersiz miktarda sürülen SPF 50 ürün, gerçekte beklenenin çok altında koruma sunar.",
                    "Dışarıda aktif güneş altında, terleme veya yüzme sonrasında güneş koruyucu genellikle her 2 saatte bir yenilenmelidir."
                ],
            },
            {
                "heading": "Mineral (İnorganik) vs Organik (Kimyasal) Filtreler",
                "paragraphs": [
                    "Çinko oksit (Zinc Oxide) ve titanyum dioksit gibi mineral filtreler genellikle hassas ciltlerde iyi tolere edilir "
                    "ancak bazı formüllerde beyaz iz bırakabilir. Modern organik (kimyasal) filtreler ise daha şeffaf ve hafif dokular "
                    "sunar; ikisi de yetkili otoritelerce izin verilen konsantrasyonlarda güvenli ve etkili koruma sağlar.",
                    "İnternette yaygın olan 'kimyasal güneş kremleri zararlıdır, yerine bitkisel yağ sürün' iddiası bilimsel değildir. "
                    "Hindistan cevizi yağı gibi doğal yağlar yeterli ve güvenilir UV koruması sağlamaz."
                ],
            },
        ],
        "takeaways": [
            "Günlük kullanım için en az SPF 30 ve geniş spektrumlu (UVA+UVB) koruma önerilir.",
            "Etiketteki korumaya yaklaşmak için yeterli miktar (iki parmak kuralı) uygulanmalıdır.",
            "Dış ortamda güneş altında her 2 saatte bir ve terleme/yüzme sonrası yenilenmelidir.",
            "Bitkisel yağlar güneş koruyucu yerine geçmez; mineral ve organik filtrelerin ikisi de güvenilir seçenektir.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – Sunscreen FAQs",
            "World Health Organization (WHO) – Radiation: Protecting Against Skin Cancer",
            "EU Cosmetics Regulation (EC No 1223/2009) – Onaylı UV Filtreleri (Annex VI)",
        ],
    },
    {
        "slug": "cilt-bakiminda-aktif-bilesenler",
        "title": "Cilt Bakımında Aktif Bileşenler: Uyumluluk ve Katmanlama Rehberi",
        "category": "Aktif Bileşenler",
        "excerpt": (
            "Retinol, C vitamini, niacinamide ve AHA/BHA asitlerini tahriş riskini büyütmeden "
            "aynı haftalık rutinde nasıl planlayabilirsiniz?"
        ),
        "read_time": "7 dk okuma",
        "accent_tone": "cream",
        "is_popular": True,
        "view_count": 446,
        "published_date": "2026-12-08",
        "updated_date": "2026-12-22",
        "sections": [
            {
                "heading": "Aktif Bileşen Nedir?",
                "paragraphs": [
                    "Kozmetik formüllerde nem, doku ve raf ömrünü sağlayan yardımcı maddelerin yanında belirli bir bakım hedefi "
                    "(ton eşitliği, eksfoliyasyon, antioksidan koruma veya hücre yenilenmesini destekleme gibi) olan maddelere "
                    "genellikle 'aktif bileşen' denir. Etkililik yalnızca bileşenin adına değil, konsantrasyonuna, pH değerine "
                    "ve formülasyon stabilitesine de bağlıdır."
                ],
            },
            {
                "heading": "Birlikte Kullanım: Doğru Bilinen Yanlışlar",
                "paragraphs": [
                    "Niacinamide ve C vitamini (L-askorbik asit) hakkında internette sıkça görülen 'asla birlikte kullanılamaz' "
                    "iddiası modern formülasyonlar için geçerli değildir; çoğu kullanıcı bu iki içeriği aynı rutinde rahatlıkla "
                    "kullanabilir. Ancak çok hassas ciltlerde farklı zaman dilimlerine (sabah C vitamini, akşam niacinamide) bölmek konforu artırabilir.",
                    "Buna karşın yüksek konsantrasyonlu retinol ile güçlü AHA/BHA asitlerini aynı akşam üst üste uygulamak "
                    "bariyer hassasiyeti, kızarıklık ve soyulma riskini yükseltir. Bu tür güçlü aktifleri farklı akşamlara "
                    "dönüşümlü (skin cycling benzeri) yerleştirmek daha dengelidir."
                ],
            },
            {
                "heading": "Uygulama Sırası ve Başlangıç Stratejisi",
                "paragraphs": [
                    "Genel pratik kural ürünlerin en ince (sulu) dokudan en yoğun (kremsi/yağlı) dokuya doğru uygulanmasıdır. "
                    "Sabah rutininde antioksidan (ör. C vitamini) + nemlendirici + güneş koruyucu; akşam rutininde ise "
                    "temizleyici + hedef aktif (ör. retinol veya BHA, haftada 2–3 kez) + bariyer destekleyici nemlendirici "
                    "sade ve etkili bir iskelet oluşturur."
                ],
            },
        ],
        "takeaways": [
            "Yüksek konsantrasyon her zaman daha iyi sonuç demek değildir; tolerans ve düzenlilik önemlidir.",
            "Niacinamide ile C vitamini genellikle uyumludur; hassasiyet olursa sabah/akşam ayrılabilir.",
            "Retinol ve güçlü eksfoliyan asitleri aynı akşam üst üste kullanmak tahriş riskini artırır.",
            "Aktif kullanılan dönemlerde gündüz güneş koruyucu kullanımı özellikle kritiktir.",
        ],
        "references": [
            "American Academy of Dermatology (AAD) – How to Layer Skin Care Products",
            "EU CosIng – Cosmetic Active Ingredients & Concentration Limits",
            "International Journal of Cosmetic Science – L-Ascorbic Acid ve Niacinamide uyumluluk değerlendirmeleri",
        ],
    },
]


INGREDIENTS: list[dict] = [
    {
        "slug": "niacinamide",
        "name": "Niacinamide",
        "inci_name": "Niacinamide",
        "turkish_name": "Niasinamid (B3 Vitamini)",
        "function_category": "Aktif Bileşen",
        "function_tags": ["Aktif Bileşen", "Bariyer Onarıcı", "Ton Dengeleyici"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler", "Yağlı", "Karma", "Hassas", "Akneye Eğilimli"],
        "summary": (
            "Suda çözünen B3 vitamini formudur; cilt bariyerini destekleme, sebum görünümünü dengeleme "
            "ve renk eşitsizliğini hafifletme konusunda en güçlü klinik veriye sahip kozmetik aktiflerden biridir."
        ),
        "mechanism": (
            "Seramid sentezini destekleyerek transepidermal su kaybını azaltmaya yardımcı olur. "
            "Melanozomların üst deri hücrelerine transferini yavaşlatarak ton farklılıklarının görünümünü yumuşatabilir."
        ),
        "typical_concentration": "%2 – %5 (bazı serumlarda %10'a kadar bulunur; %10 üzeri hassasiyet yapabilir).",
        "usage_tips": (
            "Sabah ve akşam rutinine uygundur. Daha yüksek yüzde her zaman daha iyi değildir; %4–5 aralığı "
            "araştırmalarda sıkça dengeli sonuç verir."
        ),
        "compatible_with": ["Hyaluronic Acid", "Ceramides", "Salicylic Acid", "Retinol", "Vitamin C", "Panthenol"],
        "caution_with": [
            "Çok yüksek konsantrasyonlarda (%10+) hassas ciltlerde geçici kızarıklık veya batma görülebilir.",
            "Düşük pH'lı saf C vitaminiyle birlikte hassasiyet olursa farklı saatlerde (sabah/akşam) kullanılabilir.",
        ],
        "scientific_notes": (
            "Geniş yaş ve cilt tipi yelpazesinde iyi tolere edilir. Gözenekleri 'kalıcı olarak kapatmaz'; "
            "sebum dengesi ve elastikiyet desteğiyle daha düzgün görünmesine yardımcı olur."
        ),
        "view_count": 980,
        "is_featured": True,
    },
    {
        "slug": "hyaluronic-acid",
        "name": "Hyaluronic Acid",
        "inci_name": "Hyaluronic Acid / Sodium Hyaluronate",
        "turkish_name": "Hyalüronik Asit",
        "function_category": "Nemlendirici",
        "function_tags": ["Nemlendirici", "Humektan", "Dolgunlaştırıcı Görünüm"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler", "Kuru", "Karma", "Yağlı", "Hassas"],
        "summary": (
            "Ciltte doğal olarak bulunan ve kendi ağırlığının çok üzerinde su bağlayabilen güçlü bir humektandır. "
            "Üst deri katmanına su çekerek daha dolgun ve konforlu bir görünüm sağlar."
        ),
        "mechanism": (
            "Büyük moleküllü formlar cilt yüzeyinde nem filmi oluştururken, daha düşük moleküllü formlar "
            "epidermisin üst tabakalarına daha rahat yerleşebilir."
        ),
        "typical_concentration": "%0.1 – %2 (yüzde arttıkça ürün daha yapışkan hissedilebilir).",
        "usage_tips": (
            "Hafif nemli cilde uygulanması ve hemen ardından emoliyan/nemlendirici kremle kapatılması "
            "suyun buharlaşmasını önler."
        ),
        "compatible_with": ["Niacinamide", "Ceramides", "Panthenol", "Retinol", "Vitamin C", "Glycerin"],
        "caution_with": [
            "Çok kuru iklimlerde üzeri nemlendiriciyle örtülmezse cilt yüzeyinde gerginlik hissi yaratabilir.",
        ],
        "scientific_notes": (
            "Topikal hyalüronik asit enjektabl dolgu gibi kalıcı hacim artışı sağlamaz; "
            "geçici yüzey nemlendirmesiyle ince kuruluk çizgilerini yumuşatır."
        ),
        "view_count": 910,
        "is_featured": True,
    },
    {
        "slug": "retinol",
        "name": "Retinol",
        "inci_name": "Retinol",
        "turkish_name": "Retinol (A Vitamini Türevi)",
        "function_category": "Aktif Bileşen",
        "function_tags": ["Aktif Bileşen", "Yenileyici", "Yaşlanma Karşıtı Destek"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Normal", "Yağlı", "Karma", "Akneye Eğilimli"],
        "summary": (
            "Kozmetik sınıfta en yoğun araştırılmış A vitamini türevidir. Hücre yenilenme hızını "
            "ve kollajen üretim sürecini destekleyerek ince çizgi ve doku düzensizliğinde etkilidir."
        ),
        "mechanism": (
            "Cilt içinde enzimatik adımlarla retinoik aside dönüşerek epidermal dönüşümü düzenler "
            "ve foto-yaşlanma belirtilerinin görünümünü zamanla iyileştirir."
        ),
        "typical_concentration": "%0.05 – %0.3 (başlangıç için ideal), tolerans sonrası %0.5 – %1.",
        "usage_tips": (
            "Yalnızca akşamları kuru cilde bezelye tanesi kadar sürülür. Haftada 2 geceyle başlanıp "
            "tolere edildikçe artırılır; gündüz mutlaka güneş koruyucu kullanılır."
        ),
        "compatible_with": ["Ceramides", "Hyaluronic Acid", "Niacinamide", "Panthenol", "Squalane"],
        "caution_with": [
            "Aynı akşam güçlü AHA/BHA asitleriyle birlikte kullanılması tahriş riskini artırır.",
            "Hamilelik ve emzirme döneminde retinoid kullanımı öncesinde mutlaka hekime danışılmalıdır.",
        ],
        "scientific_notes": (
            "Gözle görülür sonuçlar genellikle 8–12 haftalık düzenli kullanım gerektirir. "
            "Başlangıçta görülebilen hafif kuruluk ve pullanma 'sandviç yöntemi' (nemlendirici-retinol-nemlendirici) ile hafifletilebilir."
        ),
        "view_count": 875,
        "is_featured": True,
    },
    {
        "slug": "salicylic-acid",
        "name": "Salicylic Acid",
        "inci_name": "Salicylic Acid",
        "turkish_name": "Salisilik Asit (BHA)",
        "function_category": "Eksfoliyan",
        "function_tags": ["Eksfoliyan", "Aktif Bileşen", "Gözenek Bakımı"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Yağlı", "Karma", "Akneye Eğilimli"],
        "summary": (
            "Yağda çözünebilen beta hidroksi asittir (BHA). Gözenek içindeki sebum ve ölü hücre birikimini "
            "nazikçe gevşetmeye yardımcı olduğu için siyah nokta ve akneye eğilimli ciltlerde sıkça kullanılır."
        ),
        "mechanism": (
            "Lipofilik yapısı sayesinde sebum tabakası içinde çözünerek desmozom bağlarını yumuşatır "
            "ve yüzeydeki tıkanıklık eğilimini azaltır; ayrıca hafif yatıştırıcı özellik taşır."
        ),
        "typical_concentration": "%0.5 – %2 (AB kozmetik düzenlemesi kapsamında durulanmayan ürünlerde genel üst sınır %2'dir).",
        "usage_tips": (
            "Haftada 2–3 kez başlamak ve ardından nemlendirici uygulamak kuruluk riskini azaltır. "
            "Durulanan temizleyicilerde hassas ciltler için daha yumuşak bir giriş sağlar."
        ),
        "compatible_with": ["Niacinamide", "Hyaluronic Acid", "Ceramides", "Panthenol"],
        "caution_with": [
            "Aynı rutinde retinol veya yüksek oranlı glikolik asit ile birlikte kullanımı aşırı eksfoliyasyona yol açabilir.",
            "Salisilat duyarlılığı olan bireylerde kullanılmamalıdır.",
        ],
        "scientific_notes": (
            "Gözle görülür iyileşme düzenli ve dengeli kullanımda ortaya çıkar. "
            "Tek başına şiddetli kistik akne tedavisi olarak değerlendirilmemelidir."
        ),
        "view_count": 830,
        "is_featured": True,
    },
    {
        "slug": "vitamin-c",
        "name": "Vitamin C",
        "inci_name": "Ascorbic Acid (L-Ascorbic Acid)",
        "turkish_name": "C Vitamini (L-Askorbik Asit)",
        "function_category": "Antioksidan",
        "function_tags": ["Antioksidan", "Aktif Bileşen", "Aydınlatıcı Destek"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Normal", "Kuru", "Karma", "Yağlı"],
        "summary": (
            "Serbest radikallere karşı antioksidan koruma sunan, kollajen sentez sürecini destekleyen "
            "ve cilt tonu eşitsizliğinde aydınlık görünüm sağlayan güçlü bir aktif bileşendir."
        ),
        "mechanism": (
            "UV ve çevre kaynaklı oksidatif stresi nötralize eder; tirozinaz aktivitesi üzerinde düzenleyici rol oynayarak "
            "hiperpigmentasyon görünümünün azalmasına yardımcı olur."
        ),
        "typical_concentration": "%8 – %20 (saf L-askorbik asitte %10–15 aralığı çoğu kullanıcı için etki/tolerans dengesidir).",
        "usage_tips": (
            "Genellikle sabah rutininde güneş koruyucu öncesinde uygulanır. Hava ve ışıktan çabuk oksitlendiği için "
            "koyu cam şişede, serin yerde saklanmalıdır; koyu kahverengiye dönerse etkinliği azalmıştır."
        ),
        "compatible_with": ["Tocopherol", "Hyaluronic Acid", "Niacinamide", "Güneş Koruyucu"],
        "caution_with": [
            "Düşük pH'lı formülleri çok hassas ciltlerde karıncalanma yapabilir; bu durumda türev formlar (örn. SAP, MAP) denenebilir.",
            "Aynı anda güçlü asitler veya retinoidlerle kullanımı tahriş ihtimalini yükseltebilir.",
        ],
        "scientific_notes": (
            "E vitamini (tokoferol) ve ferulik asit ile formüle edilen L-askorbik asit kombinasyonlarının "
            "stabilitesi ve fotokoruma desteği literatürde iyi belgelenmiştir."
        ),
        "view_count": 795,
        "is_featured": True,
    },
    {
        "slug": "glycerin",
        "name": "Glycerin",
        "inci_name": "Glycerin",
        "turkish_name": "Gliserin",
        "function_category": "Nemlendirici",
        "function_tags": ["Nemlendirici", "Humektan", "Bariyer Desteği"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler", "Kuru", "Hassas", "Yağlı", "Karma"],
        "summary": (
            "Kozmetik kimyasının en güvenilir, ekonomik ve etkili nem tutucu (humektan) bileşenlerinden biridir. "
            "Neredeyse her cilt bakım formülünde nem dengesi sağlamak için bulunur."
        ),
        "mechanism": (
            "Atmosferden ve alt tabakalardan suyu stratum korneum'a çekerek bariyer esnekliğini ve yumuşaklığını korur."
        ),
        "typical_concentration": "%2 – %10 (yoğun onarıcı kremlerde daha yüksek olabilir).",
        "usage_tips": (
            "Gündüz ve gece güvenle kullanılabilir; nemlendiricilerde ve nazik temizleyicilerde temel destekçidir."
        ),
        "compatible_with": ["Niacinamide", "Hyaluronic Acid", "Ceramides", "Retinol", "Salicylic Acid", "Vitamin C"],
        "caution_with": ["Genellikle çok iyi tolere edilir; aşırı yüksek saf gliserin yapışkan hissedilebilir."],
        "scientific_notes": (
            "Popüler 'gösterişli' aktiflerin gölgesinde kalsa da klinik etkinlik açısından en sağlam "
            "temel nemlendirici maddelerden biridir."
        ),
        "view_count": 612,
        "is_featured": False,
    },
    {
        "slug": "ceramides",
        "name": "Ceramides",
        "inci_name": "Ceramide NP, AP, EOP",
        "turkish_name": "Seramidler",
        "function_category": "Bariyer Onarıcı",
        "function_tags": ["Bariyer Onarıcı", "Emoliyan", "Nemlendirici"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler", "Kuru", "Hassas", "Akneye Eğilimli"],
        "summary": (
            "Cildin doğal lipid bariyerinin temel yapı taşlarını oluşturan yağ molekülleridir. "
            "Kuru, hassas veya aktifler sonrası yıpranmış bariyeri desteklemek için idealdir."
        ),
        "mechanism": (
            "Hücreler arasındaki 'harç' görevini üstlenerek nem kaybını yavaşlatır ve dış tahriş edicilere "
            "karşı koruyucu bütünlüğü güçlendirir."
        ),
        "typical_concentration": "Genellikle %0.1 – %2; kolesterol ve yağ asitleriyle birlikte formüle edildiğinde etkililiği artar.",
        "usage_tips": (
            "Retinol veya eksfoliyan asit kullanılan rutinlerde akşam nemlendiricisi olarak bariyer dengesini korumaya yardımcı olur."
        ),
        "compatible_with": ["Retinol", "Salicylic Acid", "Glycolic Acid", "Niacinamide", "Hyaluronic Acid", "Panthenol"],
        "caution_with": ["Bilinen belirgin bir uyumsuzluk yoktur; neredeyse tüm aktiflerle uyumludur."],
        "scientific_notes": (
            "Ürünün içinde 'ceramide' yazması kadar seramidlerin kolesterol ve serbest yağ asitleriyle dengeli oranı da önemlidir."
        ),
        "view_count": 640,
        "is_featured": True,
    },
    {
        "slug": "panthenol",
        "name": "Panthenol",
        "inci_name": "Panthenol",
        "turkish_name": "Pantenol (Provitamin B5)",
        "function_category": "Yatıştırıcı",
        "function_tags": ["Yatıştırıcı", "Nemlendirici", "Bariyer Onarıcı"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler", "Hassas", "Kuru", "Karma"],
        "summary": (
            "Ciltte pantotenik aside (B5 vitamini) dönüşen, hem nem bağlayıcı hem de yatıştırıcı özelliğiyle "
            "bilinen çok yönlü bir kozmetik bileşendir."
        ),
        "mechanism": (
            "Üst deri katmanında su tutulumunu artırır ve bariyer onarım sürecine destek olarak kızarıklık/gerginlik "
            "hissini hafifletir."
        ),
        "typical_concentration": "%1 – %5.",
        "usage_tips": (
            "Hassas, rüzgârdan etkilenmiş veya aktif kullanım sonrası gerilmiş ciltlerde sabah-akşam rahatlıkla tercih edilir."
        ),
        "compatible_with": ["Ceramides", "Centella Asiatica", "Hyaluronic Acid", "Niacinamide", "Retinol"],
        "caution_with": ["Genellikle çok iyi tolere edilir; nadiren hassas bireylerde kişisel alerji görülebilir."],
        "scientific_notes": (
            "Tıbbi yara iyileştirme tedavisi yerine geçmez; kozmetik düzeyde konfor ve nemlendirme sağlar."
        ),
        "view_count": 520,
        "is_featured": False,
    },
    {
        "slug": "azelaic-acid",
        "name": "Azelaic Acid",
        "inci_name": "Azelaic Acid",
        "turkish_name": "Azelaik Asit",
        "function_category": "Aktif Bileşen",
        "function_tags": ["Aktif Bileşen", "Ton Dengeleyici", "Yatıştırıcı"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Hassas", "Akneye Eğilimli", "Karma", "Yağlı"],
        "summary": (
            "Tahıllarda doğal olarak bulunan dikarboksilik asittir. Kızarıklık görünümü, düzensiz cilt tonu "
            "ve akneye eğilimli ciltlerde dengeli toleransıyla öne çıkar."
        ),
        "mechanism": (
            "Nazik keratinizasyon düzenlemesi, antioksidan etki ve leke görünümünü hafifleten tirozinaz modülasyonu sağlar."
        ),
        "typical_concentration": "Kozmetik ürünlerde genellikle %5 – %10 (%15–20 formlar birçok ülkede reçeteli tıbbi ürün sınıfındadır).",
        "usage_tips": (
            "Haftada birkaç kez başlayarak kademeli artırılabilir; gündüz güneş koruyucu ile desteklenmelidir."
        ),
        "compatible_with": ["Niacinamide", "Hyaluronic Acid", "Ceramides", "Panthenol"],
        "caution_with": ["İlk kullanımlarda hafif kaşıntı/karıncalanma olabilir; devam ederse sıklık azaltılmalıdır."],
        "scientific_notes": (
            "Rozasea veya akne gibi klinik durumların tanısı ve yüksek oranlı ilaç seçimi için dermatolog değerlendirmesi gerekir."
        ),
        "view_count": 575,
        "is_featured": False,
    },
    {
        "slug": "glycolic-acid",
        "name": "Glycolic Acid",
        "inci_name": "Glycolic Acid",
        "turkish_name": "Glikolik Asit (AHA)",
        "function_category": "Eksfoliyan",
        "function_tags": ["Eksfoliyan", "Aktif Bileşen", "Yenileyici"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Normal", "Kuru", "Karma"],
        "summary": (
            "En küçük molekül boyutuna sahip alfa hidroksi asittir (AHA). Cilt yüzeyindeki ölü hücreleri uzaklaştırarak "
            "daha pürüzsüz ve aydınlık bir doku görünümü destekler."
        ),
        "mechanism": (
            "Suda çözünen yapısıyla stratum korneum yüzeyindeki hücreler arası bağları gevşeterek kimyasal eksfoliyasyon yapar."
        ),
        "typical_concentration": "Ev tipi kozmetik ürünlerde genellikle %4 – %10 (pH 3.5–4.0 civarında aktiftir).",
        "usage_tips": (
            "Akşamları haftada 1–2 kez kullanılması çoğu kullanıcı için yeterlidir. Güneş hassasiyetini artırdığı için "
            "ertesi gün ve düzenli olarak geniş spektrumlu SPF kullanılmalıdır."
        ),
        "compatible_with": ["Hyaluronic Acid", "Ceramides", "Glycerin", "Panthenol"],
        "caution_with": [
            "Aynı akşam retinol veya salisilik asit ile birlikte kullanımı tahriş riskini belirgin artırır.",
            "Çok hassas veya bariyeri zedelenmiş ciltlerde daha yumuşak alternatifler (laktik asit/PHA) düşünülebilir.",
        ],
        "scientific_notes": (
            "Yüksek yüzdeli kimyasal peelingler ev kullanımı için uygun değildir; uzman kontrolünde uygulanmalıdır."
        ),
        "view_count": 498,
        "is_featured": False,
    },
    {
        "slug": "lactic-acid",
        "name": "Lactic Acid",
        "inci_name": "Lactic Acid",
        "turkish_name": "Laktik Asit (AHA)",
        "function_category": "Eksfoliyan",
        "function_tags": ["Eksfoliyan", "Nemlendirici", "Yumuşak Asit"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Kuru", "Normal", "Karma", "Hassas"],
        "summary": (
            "Glikolik asitten daha büyük molekül yapısına sahip alfa hidroksi asittir. "
            "Hem nazik yüzey yenilemesi hem de nem tutma desteği sunduğu için kuru/hassas ciltlerce daha kolay tolere edilir."
        ),
        "mechanism": (
            "Ölü deri hücrelerini kademeli şekilde arındırırken doğal nemlendirme faktörleri (NMF) içinde yer alarak su bağlar."
        ),
        "typical_concentration": "%5 – %10 (düşük oranlarda pH düzenleyici olarak da formüllerde bulunur).",
        "usage_tips": (
            "Haftada 1–2 akşamla başlanır; gündüz mutlaka güneş koruyucu ile rutini desteklemek gerekir."
        ),
        "compatible_with": ["Hyaluronic Acid", "Ceramides", "Glycerin", "Squalane"],
        "caution_with": ["Retinol ve diğer eksfoliyanlarla aynı gece birleştirilmesi önerilmez."],
        "scientific_notes": (
            "İçerik listesinde en sonlarda yer aldığında eksfoliyandan ziyade pH düzenleyici görev üstlenir."
        ),
        "view_count": 405,
        "is_featured": False,
    },
    {
        "slug": "centella-asiatica",
        "name": "Centella Asiatica",
        "inci_name": "Centella Asiatica Extract",
        "turkish_name": "Centella Asiatica (Cica / Gotu Kola)",
        "function_category": "Yatıştırıcı",
        "function_tags": ["Yatıştırıcı", "Antioksidan", "Bariyer Desteği"],
        "evidence_level": "Orta",
        "suitable_skin_types": ["Hassas", "Kuru", "Akneye Eğilimli", "Tüm ciltler"],
        "summary": (
            "Madecassoside ve asiaticoside gibi biyoaktif bileşenler içeren, özellikle hassaslaşmış "
            "ve kızarıklığa yatkın ciltleri rahatlatmak amacıyla kullanılan botanik bir özüttür."
        ),
        "mechanism": (
            "Hafif antioksidan ve yatıştırıcı yollar üzerinden cilt konforunu destekleyerek nem bariyerinin "
            "sakinleşmesine katkıda bulunur."
        ),
        "typical_concentration": "Ekstrakt oranı formüle göre değişir; standardize triterpenler (%0.1–1) yaygın olarak kullanılır.",
        "usage_tips": (
            "Sabah ve akşam nemlendirici ya da serum adımlarında aktiflerin yan etkilerini dengelemek için iyi bir eşlikçidir."
        ),
        "compatible_with": ["Panthenol", "Ceramides", "Niacinamide", "Retinol", "Salicylic Acid"],
        "caution_with": ["Nadir de olsa botanik özüt alerjisi olanlarda yama testi önerilir."],
        "scientific_notes": (
            "Yatıştırıcı etkisi için umut verici klinik çalışmalar mevcuttur; ancak tek başına ciddi inflamatuvar "
            "cilt hastalıklarının tedavisi olarak sunulmamalıdır."
        ),
        "view_count": 462,
        "is_featured": False,
    },
    {
        "slug": "zinc-oxide",
        "name": "Zinc Oxide",
        "inci_name": "Zinc Oxide",
        "turkish_name": "Çinko Oksit",
        "function_category": "Güneş Filtresi",
        "function_tags": ["Güneş Filtresi", "Yatıştırıcı", "Mineral Koruma"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Hassas", "Tüm ciltler", "Yağlı", "Akneye Eğilimli"],
        "summary": (
            "Geniş spektrumlu UVA ve UVB koruması sağlayan mineral (inorganik) güneş filtresidir. "
            "Aynı zamanda yatıştırıcı özelliği nedeniyle bebek ve hassas cilt ürünlerinde de sıkça yer alır."
        ),
        "mechanism": (
            "UV radyasyonunu büyük ölçüde absorbe ederek ve bir kısmını yansıtarak cildi fotohasardan korumaya yardımcı olur."
        ),
        "typical_concentration": "AB düzenlemelerinde UV filtresi olarak üst sınır genellikle %25'tir.",
        "usage_tips": (
            "Sabah rutininin son adımı olarak yeterli miktarda uygulanmalı ve açık havada her 2 saatte bir yenilenmelidir."
        ),
        "compatible_with": ["Vitamin C", "Niacinamide", "Ceramides", "Hyaluronic Acid"],
        "caution_with": ["Koyu cilt tonlarında renksiz formlar beyaz iz (white cast) bırakabilir; renkli (tinted) formlar iyi alternatiftir."],
        "scientific_notes": (
            "İnce öğütülmüş veya nano formlar kozmetik estetiği iyileştirir; AB bilimsel komiteleri tarafından topikal güvenlik sınırları tanımlanmıştır."
        ),
        "view_count": 438,
        "is_featured": False,
    },
    {
        "slug": "tocopherol",
        "name": "Tocopherol",
        "inci_name": "Tocopherol",
        "turkish_name": "E Vitamini (Tokoferol)",
        "function_category": "Antioksidan",
        "function_tags": ["Antioksidan", "Emoliyan", "Formül Stabilizatörü"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Kuru", "Normal", "Karma", "Hassas"],
        "summary": (
            "Yağda çözünen güçlü bir antioksidandır. Hem cildin lipid tabakasını oksidatif stresten korumaya "
            "yardımcı olur hem de kozmetik ürünün içindeki yağların bozulmasını geciktirir."
        ),
        "mechanism": (
            "Serbest radikalleri yakalayarak lipid peroksidasyonunu azaltır; C vitamini ile birlikte kullanıldığında "
            "antioksidan sinerji oluşturur."
        ),
        "typical_concentration": "%0.1 – %1 (ürünü stabilize etmek için düşük oranlarda bile etkilidir).",
        "usage_tips": (
            "C vitamini serumlarında ve nemlendirici kremlerde sıkça yer alır."
        ),
        "compatible_with": ["Vitamin C", "Squalane", "Ceramides", "Retinol"],
        "caution_with": ["Saf yüksek oranlı yağ formunda çok akneye eğilimli ciltlerde ağırlık hissi verebilir."],
        "scientific_notes": (
            "'E vitamini kapsülünü yara izine sürmek izi tamamen siler' iddiası bilimsel çalışmalarla desteklenmemektedir."
        ),
        "view_count": 374,
        "is_featured": False,
    },
    {
        "slug": "squalane",
        "name": "Squalane",
        "inci_name": "Squalane",
        "turkish_name": "Skualan",
        "function_category": "Nemlendirici",
        "function_tags": ["Nemlendirici", "Emoliyan", "Bariyer Desteği"],
        "evidence_level": "Orta",
        "suitable_skin_types": ["Tüm ciltler", "Kuru", "Karma", "Hassas", "Yağlı"],
        "summary": (
            "İnsan sebumunda doğal olarak bulunan skualenin hidrojene edilmiş, daha kararlı ve oksidasyona dayanıklı formudur. "
            "Hafif dokusuyla yağlı his bırakmadan yumuşaklık verir."
        ),
        "mechanism": (
            "Cilt yüzeyinde ince bir emoliyan tabaka oluşturarak transepidermal su kaybını azaltmaya ve pürüzsüz hissettirmeye yardımcı olur."
        ),
        "typical_concentration": "%1 – %10 (tek başına yağ serumu olarak daha yüksek oranda da sunulabilir).",
        "usage_tips": (
            "Su bazlı serumlardan sonra nemi hapsetmek için veya nemlendiriciye 1–2 damla eklenerek kullanılabilir."
        ),
        "compatible_with": ["Retinol", "Ceramides", "Hyaluronic Acid", "Niacinamide", "Vitamin C"],
        "caution_with": ["Genellikle iyi tolere edilir; aşırı miktarda sürülürse parlaklık yapabilir."],
        "scientific_notes": (
            "Modern kozmetikte çoğunlukla şeker kamışı veya zeytin kaynaklı bitkisel skualan tercih edilir."
        ),
        "view_count": 356,
        "is_featured": False,
    },
    {
        "slug": "phenoxyethanol",
        "name": "Phenoxyethanol",
        "inci_name": "Phenoxyethanol",
        "turkish_name": "Fenoksietanol",
        "function_category": "Koruyucu",
        "function_tags": ["Koruyucu", "Mikrobiyal Güvenlik"],
        "evidence_level": "Yüksek",
        "suitable_skin_types": ["Tüm ciltler"],
        "summary": (
            "Su içeren kozmetik ürünlerde bakteri, küf ve maya üremesini önleyen yaygın ve güvenli bir koruyucudur. "
            "Ürünlerin raf ömrü boyunca güvenle kullanılabilmesini sağlar."
        ),
        "mechanism": (
            "Mikroorganizmaların hücre zarlarını etkileyerek su bazlı formüllerin bozulmasını engeller; "
            "bu sayede paraben alternatifi olarak pek çok modern üründe tercih edilir."
        ),
        "typical_concentration": "AB Kozmetik Tüzüğü kapsamında izin verilen en yüksek konsantrasyon %1'dir.",
        "usage_tips": (
            "İçerik listesinde koruyucu görmek korkutucu değildir; koruyucusuz su bazlı ürünler kısa sürede "
            "bakteri ve küf üreterek cilt için gerçek risk oluşturur."
        ),
        "compatible_with": ["Neredeyse tüm kozmetik formüller ve aktiflerle uyumludur."],
        "caution_with": [
            "Çok nadir durumlarda koruyucu alerjisi olan hassas bireylerde tahriş görülebilir.",
            "3 yaş altı çocuklarda bez bölgesi ürünlerinde AB kuralları gereği ek sınırlamalar uygulanır.",
        ],
        "scientific_notes": (
            "'Koruyucusuz doğal krem en iyisidir' algısı yanıltıcıdır; onaylı sınırlar içindeki koruyucular "
            "tüketici sağlığını mikrobiyal kontaminasyondan korur."
        ),
        "view_count": 418,
        "is_featured": False,
    },
]
