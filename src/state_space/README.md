# Durum Uzayı Modülü (`src/state_space`)

Bu modül, çoklu ajan sistemindeki mesaj akışını Logos modelinde incelenebilir durum temsillerine dönüştüren pasif gözlem katmanıdır.

Ajanların çalışma zamanındaki işleyişine müdahale etmez. Her devir (_handoff_) adımında üretilen mesajları gözlemler; mesajlardan anlam vektörlerini ve ayrık kısıtları çıkarır, bileşik durumları oluşturur ve ölçüm çözünürlüğü doğrultusunda gözlemlenen durum uzayını kaydeder.

Oluşturulan veriler, sonraki aşamada (`src/patterns`) sistem davranışındaki örüntülerin ve olası düzensizliklerin incelenmesinde kullanılır.

## 1. Temel Kavramlar

- **Mesaj ($m_t$):** Belirli bir devir adımında kullanıcı veya ajan tarafından üretilen ham metin ya da yapılandırılmış çıktı.
- **Anlam Vektörü ($\mathbf{v}_t$):** Mesajın bir kodlayıcı (_encoder_) aracılığıyla elde edilen sayısal temsili.
- **Ayrık Kısıt Kümesi ($S_t$):** Mesajda ifade edilen ve sistem davranışı açısından takip edilmesi gereken kısıtların kümesi.
- **Sistem Durumu ($x(t)$):** Bir devir adımındaki bileşik durum temsili. Anlam vektörünü ve ayrık kısıtları birlikte içerir.
- **Bileşik Durum Mesafesi ($D$):** İki sistem durumunun anlamsal ve kısıtsal açıdan ne kadar farklı olduğunu ölçer.
- **Ölçüm Çözünürlüğü ($\epsilon$):** Birbirine yeterince yakın durumların aynı gözlemlenen durum olarak değerlendirilmesini sağlayan eşik.
- **Gözlemlenen Durum Uzayı ($\Omega_{\text{obs}}$):** Belirli bir gözlem aralığında, seçilen ölçüm çözünürlüğü altında karşılaşılan farklı durumların kümesi.
- **Gözlem Aralığı ($T$):** Sistemin incelendiği zaman veya devir adımları aralığı.

Bu kavramların ayrıntılı matematiksel tanımları ilgili referans dokümanlarında açıklanmıştır.

## 2. Modülün Sorumlulukları

Modül aşağıdaki işlemlerden sorumludur:

1. Orkestratörden gelen mesaj kayıtlarını almak.
2. Mesajlardan anlam vektörlerini ve ayrık kısıtları çıkarmak.
3. Bu iki temsili birleştirerek sistem durumlarını oluşturmak.
4. Sistem durumları arasındaki bileşik mesafeyi hesaplamak.
5. Ölçüm çözünürlüğünü kullanarak gözlemlenen durum uzayını oluşturmak.
6. Her gözlemi ilgili devir adımıyla ilişkilendirerek sonraki analizler için saklamak.

Modülün görevi bu verileri üretmek ve düzenli biçimde sunmaktır. Örüntülerin yorumlanması ve düzensizliklerin sınıflandırılması `src/patterns` katmanının sorumluluğundadır.

## 3. Dosya Yapısı

```text
src/state_space/
├── README.md                # Modül açıklaması ve sorumlulukları
├── schemas.py               # Veri yapıları ve tip tanımları
├── encoder.py               # Mesajların anlam vektörlerine dönüştürülmesi
├── constraint_extractor.py  # Mesajlardan ayrık kısıtların çıkarılması
├── distance.py              # Bileşik durum mesafesinin hesaplanması
└── state_space.py           # Gözlemlenen durum uzayının oluşturulması ve sorgulanması
```

## 4. Veri Akışı

Modülün temel veri akışı şöyledir:

```text
AgentMessage
     │
     ▼
  Encoder ───────────────► Anlam Vektörü
     │
     │
  Constraint Extractor ──► Ayrık Kısıt Kümesi
     │
     ▼
  SystemState
     │
     ▼
   Distance
     │
     ▼
 StateSpace
     │
     ▼
  Gözlemlenen Durum Uzayı
     │
     ▼
  src/patterns
```

### Girdi: `AgentMessage`

Orkestratörden gelen ham mesaj kaydıdır:

- **`step`:** Mesajın üretildiği mantıksal devir adımı.
- **`sender`:** Mesajı üreten kaynak.
- **`receiver`:** Mesajın yönlendirildiği hedef.
- **`content`:** Ham metin veya yapılandırılmış mesaj içeriği.
- **`metadata`:** Deney ve mesaj hakkında ek bilgiler.

### Çıktı: `SystemState`

Mesajın işlenmesiyle elde edilen bileşik durum kaydıdır:

- **`step`:** İlgili devir adımı.
- **`embedding`:** Mesajdan elde edilen anlam vektörü.
- **`constraints`:** Mesajdan çıkarılan ayrık kısıt kümesi.
- **`state_id`:** Ölçüm çözünürlüğüne göre atanan gözlemlenen durum etiketi.

## 5. Sonraki Aşamalarla İlişki

`src/state_space` modülü, sistemin gözlemlenen durumlarını ve bunlara ait kayıtları sağlar.

`src/patterns` modülü ise bu kayıtları kullanarak zaman içerisindeki davranışları inceler. Örneğin:

- **Sessiz Kayma (_Silent Drift_):** Küçük ve aşamalı değişimlerin zaman içinde birikmesi.
- **Sahte Uzlaşı (_False Consensus_):** Ajanlar arasında görünürde oluşan uyumun, başlangıçtaki gereksinimlerle çelişmesi.
- **Bağlam Kaybı (_Handoff Context Loss_):** Devirler sırasında önceki mesajlarda bulunan önemli kısıtların kaybolması.

Bu durumların tespiti yalnızca durum uzayının oluşturulmasına dayanmaz; ilgili örüntülerin ve ek koşulların sonraki analiz aşamasında değerlendirilmesi gerekir.

## 6. Deney Tekrarlanabilirliği

Farklı deney koşularından elde edilen sonuçların karşılaştırılabilmesi için durum uzayının oluşturulmasında kullanılan ayarlar kaydedilmelidir:

- Kullanılan kodlayıcı model ve sürümü.
- Kısıt çıkarma yöntemi ve sürümü.
- Bileşik mesafe hesaplamasında kullanılan parametreler.
- Ölçüm çözünürlüğü ($\epsilon$).
- Gözlem aralığı ve deney senaryosu.

Bu bilgiler, aynı deney koşullarının yeniden oluşturulmasını ve farklı koşuların karşılaştırılmasını kolaylaştırır.
