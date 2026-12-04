[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Anlam Vektörü ($\mathbf{v}_t$)

## 1. Ne İşe Yarar?

Anlam Vektörü, bir devir adımında ajanlar arasında iletilen ham metin veya JSON mesajının ($m_t$), derin öğrenme tabanlı bir kodlayıcı (_encoder_) modelden geçirilmesiyle elde edilen sayısal temsilidir.

Kodlayıcı model, mesajın bağlamını ve anlamsal içeriğini çok boyutlu bir vektör aracılığıyla temsil eder. Böylece farklı ifadelerle yazılmış olsa bile benzer anlamlar taşıyan mesajların anlamsal yakınlığını vektörler üzerinden inceleyebiliriz.

Anlam Vektörü, [Yoğun Vektör](../descriptions/yogun_vektor.md) ve [Birim Normalize Vektör](../descriptions/birim_normalize_vektor.md) özelliklerine sahiptir.

## 2. Matematiksel Tanımı

Bir devir adımında iletilen $m_t$ mesajının kodlayıcı modelden geçirilmesiyle elde edilen ham vektör şu şekilde gösterilir:

$$
\mathbf{e}_t = E(m_t)
$$

Burada:

- **$m_t$:** Ajanlar arasında iletilen ham metin veya JSON mesajı.
- **$E$:** Mesajı sayısal bir temsile dönüştüren kodlayıcı fonksiyonu.
- **$\mathbf{e}_t$:** Kodlayıcı modelin ürettiği ham embedding vektörü.

Ham vektör, L2 normalizasyon işleminden geçirilerek Anlam Vektörü elde edilir:

$$
\mathbf{v}_t = \frac{\mathbf{e}_t}{\|\mathbf{e}_t\|_2}
$$

Anlam Vektörü, $d$ boyutlu bir uzayda aşağıdaki gibi gösterilebilir:

$$
\mathbf{v}_t = [v_1, v_2, \ldots, v_d]
$$

Temel özellikleri:

- **Boyut ($d$):** Kullanılan encoder modelin belirlediği sabit bileşen sayısıdır. Örneğin 768 boyutlu bir model, her mesaj için 768 bileşenli bir vektör üretir.
- **Bileşenler:** Her bileşen, mesajın öğrenilmiş sayısal temsilinin bir parçasıdır. Tek tek bileşenlerin doğrudan insan tarafından yorumlanabilir anlamları olması gerekmez.
- **Norm:** L2 normalizasyonundan sonra vektörün Öklid uzunluğu 1 olur:

  $$
  \|\mathbf{v}_t\|_2 = 1
  $$

Birim normalize edilmiş vektörün her bileşeni $[-1, 1]$ aralığındadır. Ancak bu aralık, vektörün bütün bileşenlerinin birlikte taşıdığı anlamsal bilgiyi tek başına açıklamaz.

## 3. İki Anlam Vektörü Nasıl Karşılaştırılır?

Anlam vektörleri birim normalize edildiği için ($\|\mathbf{v}_t\|_2 = 1$) tüm vektörlerinin geometrik uzunluğu $1$'e eşittir. Uzunluk farkı ortadan kalktığı için iki mesajı anlamsal olarak karşılaştırmak, uzayda gösterdikleri **yönler arasındaki açıyı ($\theta$)** ölçmeye indirgenir.

### Karşılaştırma Ölçütleri: Kosinüs Benzerliği ve Kosinüs Mesafesi

İki birim vektör arasındaki yön uyumu iki adımda sayısallaştırılır:

1. **Kosinüs Benzerliği ($\operatorname{sim}$):** İki vektörün aynı yöne ne kadar baktığını ölçer. Vektörler birim uzunlukta olduğu için aralarındaki açının kosinüsü doğrudan **skaler çarpıma** (aynı sıradaki bileşenlerin çarpılıp toplanmasına) eşittir:

   $$
   \operatorname{sim}(\mathbf{v}_a, \mathbf{v}_b) = \cos(\theta) = \mathbf{v}_a \cdot \mathbf{v}_b = \sum_{i=1}^{d} v_{a,i} \cdot v_{b,i}
   $$

2. **Kosinüs Mesafesi ($d_{\cos}$):** `MultiAgent-Logos` sisteminde benzerlikten çok, bir adımın başlangıç hedefinden ne kadar **saptığını** ölçmemiz gerekir. Benzerlik skorunun $1$'den çıkarılmasıyla iki vektör arasındaki anlamsal uzaklık elde edilir:

   $$
   d_{\cos}(\mathbf{v}_a, \mathbf{v}_b) = 1 - (\mathbf{v}_a \cdot \mathbf{v}_b)
   $$

Bu ölçütün sınır değerleri şu şekilde yorumlanır:

- **$\theta = 0^\circ$ ($\mathbf{v}_a \cdot \mathbf{v}_b = 1 \implies d_{\cos} = 0$):** İki vektör birebir aynı yöne bakar; mesajlar arasında anlamsal sapma yoktur.
- **$\theta = 90^\circ$ ($\mathbf{v}_a \cdot \mathbf{v}_b = 0 \implies d_{\cos} = 1$):** İki vektör birbirine diktir; mesajların konusu birbirinden tamamen kopmuştur.

### Somut Senaryo ve Hesaplama

- Birinci ajan, ikinci ajana şu mesajı iletiyor:
  - _"Veriyi bellek dostu bir şekilde sırala."_
- İkinci bir durumda ise benzer bir amaç farklı kelimelerle ifade ediliyor:
  - _"RAM kullanımını düşük tutarak diziyi düzenle."_

Gerçek bir kodlayıcı (_encoder_) model bu mesajları kendi boyutunda ($d = 384, 768$ vb.) vektörlere dönüştürür. Karşılaştırma mantığını görmek için birim uzunlukta iki boyutlu temsili vektörler kullanalım:

$$
\mathbf{v}_1 = [1,\; 0]
$$

$$
\mathbf{v}_2 = [0.8,\; 0.6]
$$

**1. Adım — Kosinüs Benzerliği (Skaler Çarpım):**

$$
\operatorname{sim}(\mathbf{v}_1, \mathbf{v}_2) = \mathbf{v}_1 \cdot \mathbf{v}_2 = (1 \times 0.8) + (0 \times 0.6) = 0.8
$$

**2. Adım — Kosinüs Mesafesi ($d_{\cos}$):**

$$
d_{\cos}(\mathbf{v}_1, \mathbf{v}_2) = 1 - 0.8 = 0.2
$$

### Yorum

Elde edilen $0.8$ benzerlik ve $0.2$ mesafe değeri, kelimeler tamamen değişmiş olsa bile iki mesajın vektör uzayında birbirine çok yakın yönlere baktığını gösterir. Gözlem katmanımızda bu düşük $d_{\cos}$ değeri, genel konunun korunduğuna işaret eder; ancak mesajdaki her bir açık kısıtın eksiksiz aktarıldığını tek başına garanti etmez.

## 4. Tek Başına Neden Yetersiz? (Kritik Notlar)

Anlam Vektörü, mesajların genel anlamsal içeriğini temsil etmekte kullanışlıdır. Ancak bu temsil, mesajdaki bütün ayrıntıların ve açık kısıtların eksiksiz korunacağını garanti etmez.

Örneğin:

- **Sayısal ayrıntılar:** "Sıcaklık 20 dereceyi geçmemeli" ve "Sıcaklık 30 dereceyi geçmemeli" ifadeleri anlamsal açıdan oldukça yakın temsil edilebilir. Ancak aralarındaki sayısal fark sistem açısından kritik olabilir.
- **Olumsuzluklar:** "Bu işlemi gerçekleştir" ve "Bu işlemi gerçekleştirme" ifadeleri benzer kelimeler içerse de birbirine zıt talimatlardır.
- **Kesin kısıtlar:** "En fazla 5 işlem yap" gibi açık sınırların yalnızca anlamsal yakınlık üzerinden değerlendirilmesi yeterli değildir.

Bu nedenle Anlam Vektörü, mesajın genel anlamını temsil ederken açık ve kesin kısıtları tek başına yönetmek için kullanılmamalıdır.

`MultiAgent-Logos` projesinde bu eksikliği gidermek için **Anlam Vektörü** ($\mathbf{v}_t$), **[Kısıt Kümesi](01_02_kısıt_kumesi)** ($S_t$) ile birlikte değerlendirilir. Böylece anlamsal benzerlik korunurken sayısal sınırlar, yasaklar ve diğer açık koşullar da ayrı olarak takip edilebilir.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
