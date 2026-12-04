[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Bileşik Durum Mesafesi ($D$) ve Çözünürlük ($\epsilon$)

## 1. Ne İşe Yarar?

`MultiAgent-Logos` gözlem katmanında her sistem durumu $x(t) = (\mathbf{v}_t, S_t)$ iki farklı matematiksel uzaydan gelen bileşenlerden oluşur. İki farklı **devir** adımındaki durumu tek bir ölçüt altında kıyaslayabilmek için, sürekli anlamsal sapmayı ölçen [Anlam Vektörü](01_01_anlam_vektoru.md) mesafesi ($d_{\cos}$) ile ayrık kural değişimini ölçen [Kısıt Kümesi](01_02_kisit_kumesi.md) mesafesi ($d_{\text{set}}$) tek bir **Bileşik Durum Mesafesi ($D$)** denkleminde birleştirilir.

Elde edilen bu mesafe değeri, sistemin **Ölçüm Çözünürlüğü ($\epsilon$)** eşiğiyle karşılaştırılarak ajanlar arası geçişte gerçek bir durum değişimi yaşanıp yaşanmadığına karar verilir.

## 2. Matematiksel Tanımı

İki sistem durumu $x_a = (\mathbf{v}_a, S_a)$ ve $x_b = (\mathbf{v}_b, S_b)$ arasındaki **Bileşik Durum Mesafesi** ($D$), iki alt mesafenin konveks birleşimi (ağırlıklı toplamı) olarak tanımlanır:

$$
D(x_a, x_b) = \alpha \cdot d_{\cos}(\mathbf{v}_a, \mathbf{v}_b) + (1 - \alpha) \cdot d_{\text{set}}(S_a, S_b)
$$

Burada:

- **$d_{\cos}(\mathbf{v}_a, \mathbf{v}_b) \in [0, 1]$:** İki adım arasındaki anlamsal konu sapmasını gösteren Kosinüs Mesafesidir.
- **$d_{\text{set}}(S_a, S_b) \in [0, 1]$:** İki adım arasındaki açık kısıt ve kural farklılığını gösteren Jaccard Mesafesidir.
- **$\alpha \in [0, 1]$ (Ağırlık Katsayısı):** Genel konu bütünlüğü ile keskin kural takibi arasındaki dengeyi belirleyen kalibrasyon parametresidir.

Her iki alt mesafe de $[0, 1]$ aralığında tanımlı olduğu ve katsayılar toplamı $\alpha + (1 - \alpha) = 1$ şartını sağladığı için, bileşik mesafe her zaman $D(x_a, x_b) \in [0, 1]$ aralığında kalır.

### Denge Katsayısı ($\alpha$) Seçimi

$\alpha$ parametresi evrensel bir sabit değildir; gözlemlenen görevin yapısal katılığına göre belirlenir:

| Görev Profili                                                                               |             $\alpha$ Eğilimi             | Davranışsal Etkisi                                                                                                       |
| :------------------------------------------------------------------------------------------ | :--------------------------------------: | :----------------------------------------------------------------------------------------------------------------------- |
| **Katı Kural ve Spesifikasyon Görevleri** _(Kod üretimi, API kontratı, güvenlik kuralları)_ | **Düşük $\alpha$** _(örn. $0.3 - 0.4$)_  | $(1 - \alpha)$ katsayısı büyür; tek bir kısıtın bile silinmesi toplam mesafeyi hızla $\epsilon$ sınırının üzerine taşır. |
| **Dengeli Akışlar** _(Teknik planlama, yapılandırılmış raporlama)_                          |     **Orta $\alpha$** _(örn. $0.5$)_     | Konu yönelimi ile açık kısıtların korunumu eşit ağırlıkta değerlendirilir.                                               |
| **Serbest Yorum ve Özetleme Görevleri** _(Metin derleme, beyin fırtınası)_                  | **Yüksek $\alpha$** _(örn. $0.7 - 0.8$)_ | Ana konunun korunması ön planda tutulur; katı anahtar-değer eşleşmeleri ikincil kalır.                                   |

## 3. Ölçüm Çözünürlüğü ($\epsilon$) ve Durum Uzayı İnşası

Logos çerçevesine göre düzen ve düzensizlik, gözlemcinin ölçüm hassasiyetinden bağımsız tanımlanamaz. **Ölçüm Çözünürlüğü ($\epsilon \in (0, 1)$)**, gözlem katmanının iki sistem durumunu birbirinden ayırt edebilmesi için gereken **minimum mesafe eşiğidir**.

Ajanlar aynı görevi kusursuz aktarsa bile cümle kurgusu değiştiği için $D(x_a, x_b)$ hiçbir zaman tam $0$ çıkmaz. $\epsilon$ sabiti, kontrol sistemlerindeki tolerans yarıçapı (_deadband_) gibi çalışarak bu doğal salınımı filtreler:

- **$D(x_a, x_b) < \epsilon$ (Ayırt Edilemez — Aynı Durum):** Aradaki fark, aynı anlamın farklı kelimelerle ifade edilmesinden kaynaklanan masum yeniden ifade etme (_paraphrasing_) gürültüsü kabul edilir. Sistem aynı durum hücresinde kalır.
- **$D(x_a, x_b) \ge \epsilon$ (Ayırt Edilebilir — Durum Sıçraması):** Mesafe tolerans sınırını aşmıştır.

## 4. Somut Senaryo ve Hesaplama

Kural hassasiyeti yüksek bir görevde parametrelerin $\alpha = 0.4$ ve $\epsilon = 0.25$ olarak kalibre edildiğini varsayalım:

- **Başlangıç Durumu ($x_0$):** _"Harici kütüphane kullanmadan Python ile hızlı sıralama yaz."_
- **Devir Sonrası Durum ($x_1$):** _"NumPy kullanarak Python ile hızlı sıralama yaz."_

Önceki adımlarda hesaplanan alt mesafeler:

- Kosinüs Mesafesi: $d_{\cos}(\mathbf{v}_0, \mathbf{v}_1) = 0.06$ _(Konu aynı kaldığı için tek başına $\epsilon$'un altında)_
- Jaccard Mesafesi: $d_{\text{set}}(S_0, S_1) = 0.67$ _(Harici kütüphane yasağı bozulduğu için yüksek)_

**Bileşik Durum Mesafesi Hesabı:**

$$
D(x_0, x_1) = 0.4 \cdot (0.06) + 0.6 \cdot (0.67) = 0.024 + 0.402 = 0.426
$$

**Karar:** Elde edilen $D(x_0, x_1) = 0.426$ değeri, belirlenen $\epsilon = 0.25$ eşiğini aştığı için ($0.426 \ge 0.25$), gözlem katmanı bu geçişi masum bir üslup değişikliği olarak yutmaz;

## 5. Sessiz Arıza Modlarının Durum Uzayındaki İmzaları

Bileşik mesafe ($D$) ve ölçüm çözünürlüğü ($\epsilon$) birlikte kullanıldığında, çalışma zamanı hatası üretmeyen üç mantıksal bozulma şu koşullarla ayrıştırılır:

- **Sessiz Kayma (_Silent Drift_):** Ardışık adımlarda $D(x_t, x_{t+1}) < \epsilon$ kalır (her geçiş tek başına masum görünür), ancak küçük sapmalar birikerek kök durumla mesafe $D(x_0, x_k) \ge \epsilon$ sınırını aşar.
- **Sahte Uzlaşı (_False Consensus_):** Ardışık iki ajan birbirinin hatalı varsayımını onayladığı için $D(x_t, x_{t+1}) \ll \epsilon$ olur (sistem aynı hücreye kilitlenir), ancak bulundukları ortak nokta başlangıç hedefinden $D(x_0, x_t) \ge \epsilon$ kadar uzaktadır.
- **Bağlam Kaybı (_Handoff Context Loss_):** $d_{\cos}$ düşük kalsa dahi $d_{\text{set}}$ bileşenindeki ani sıçrama nedeniyle tek adımda $D(x_{t-1}, x_t) \ge \epsilon$ koşulu tetiklenir.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
