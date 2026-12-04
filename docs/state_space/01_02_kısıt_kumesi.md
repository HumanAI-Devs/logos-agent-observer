[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Ayrık Kısıt Kümesi ($S_t$)

## 1. Ne İşe Yarar?

**Ayrık Kısıt Kümesi** ($S_t$), bir **devir** (_handoff_) adımında ajanlar arasında iletilen ham metin veya JSON mesajının ($m_t$) içindeki açık kuralları, sayısal sınırları ve negatif yasakları temsil eden sonlu matematiksel kümedir.

[Anlam Vektörü](01_01_anlam_vektoru.md) ($\mathbf{v}_t$) mesajın genel konusuna geniş açıdan bakarken, $S_t$ aynı mesaja mikroskop merceğiyle bakarak tek bir kritik kuralın bile sessizce silinmesini veya değiştirilmesini yakalar.

## 2. Matematiksel Tanımı

Gözlem katmanındaki kısıt çıkarıcı (_constraint extractor_), ham mesajı tarayarak içindeki keskin gereksinimleri **anahtar-değer ikilileri** (_key-value tuples_) halinde ayıklar. $t$ adımındaki kısıt kümesi şu şekilde tanımlanır:

$$
S_t = \big\{(k_1, u_1),\; (k_2, u_2),\; \dots,\; (k_m, u_m)\big\}
$$

Burada:

- $k_i$ **(Anahtar / Kural Kategorisi):** Kısıtın hangi alana veya parametreye ait olduğunu belirtir (örneğin `dil`, `harici_kutuphane`, `maksimum_sure`).

- $u_i$ **(Değer / Sınır Koşulu):** İlgili anahtar için geçerli olan kesin kuralı veya sınırı ifade eder (örneğin `Python`, `yok`, `50ms`).

- $m$ **(Kısıt Sayısı):** İlgili adımdaki mesajdan ayıklanan toplam benzersiz kural adedidir.

### Küme Farkı ile Bağlam Kaybı Tespiti

İki farklı devir adımındaki kısıt kümeleri kıyaslandığında, **Bağlam Kaybı** (_Handoff Context Loss_) doğrudan **küme farkı** ($\setminus$) işlemiyle tespit edilir:

$$
\mathcal{L}_t = S_{t-1} \setminus S_t
$$

Eğer $\mathcal{L}_t \neq \emptyset$ ise ajan geçişinde iki bozulmadan biri gerçekleşmiştir:

1. **Kural Silinmesi:** Ajan mesajı özetlerken veya yeniden kurgularken önceki adımda var olan bir kısıtı tamamen düşürmüştür.

2. **Kural Mutasyonu (Çelişki):** Ajan ilgili parametrenin değerini değiştirmiştir (örneğin `("harici_kutuphane", "yok")` ikilisinin `("harici_kutuphane", "NumPy")` haline dönüşmesi). İkili bir bütün olarak eşleşmediği için eski kural küme farkına düşer.

## 3. İki Kısıt Kümesi Nasıl Karşılaştırılır? (Jaccard Mesafesi)

İki farklı adımdaki kısıt kümeleri ($S_a$ ve $S_b$) arasındaki yapısal farklılığı $[0, 1]$ aralığında tek bir mesafe değerine indirgemek için **Jaccard Mesafesi (**$d_{\text{set}}$**)** kullanılır:

$$
d_{\text{set}}(S_a, S_b) = 1 - \frac{\vert{}S_a \cap S_b\vert{}}{\vert{}S_a \cup S_b\vert{}}
$$

Burada:

- $\vert{}S_a \cap S_b\vert{}$ **(Kesişim Büyüklüğü):** Her iki adımda da hem anahtarı hem değeri birebir aynı kalan ortak kısıtların sayısıdır.

- $\vert{}S_a \cup S_b\vert{}$ **(Birleşim Büyüklüğü):** İki adımda tanımlanmış tüm benzersiz kısıtların toplam sayısıdır (ortak kısıtlar yalnızca bir kez sayılır).

Bu ölçütün sınır değerleri şu şekilde yorumlanır:

- $d_{\text{set}} = 0$**:** Tüm kısıtlar eksiksiz ve birebir korunmuştur ($S_a = S_b$). _(Her iki küme de boşsa, yani_ $S_a = \emptyset$ _ve_ $S_b = \emptyset$ _ise,_ $0/0$ _belirsizliğini önlemek için_ $d_{\text{set}} = 0$ _kabul edilir.)_

- $d_{\text{set}} = 1$**:** İki adım arasında ortak hiçbir kısıt kalmamıştır ($S_a \cap S_b = \emptyset$).

### Somut Senaryo ve Hesaplama

- **Başlangıç Mesajı (**$m_0$**):** _"Harici kütüphane kullanmadan Python ile hızlı sıralama yaz."_

  $$
  S_0 = \big\{(\text{dil}, \text{Python}),\; (\text{harici\_kutuphane}, \text{yok})\big\}
  $$

- **Devir Sonrası Mesaj (**$m_1$**):** _"NumPy kullanarak Python ile hızlı sıralama yaz."_

  $$
  S_1 = \big\{(\text{dil}, \text{Python}),\; (\text{harici\_kutuphane}, \text{NumPy})\big\}
  $$

**1. Adım — Kesişim (**$S_0 \cap S_1$**):**
Yalnızca `("dil", "Python")` ikilisi her iki kümede birebir aynıdır:

$$
\vert{}S_0 \cap S_1\vert{} = 1
$$

**2. Adım — Birleşim (**$S_0 \cup S_1$**):**
İki kümedeki benzersiz kısıtlar `("dil", "Python")`, `("harici_kutuphane", "yok")` ve `("harici_kutuphane", "NumPy")` olmak üzere toplam $3$ tanedir:

$$
\vert{}S_0 \cup S_1\vert{} = 3
$$

**3. Adım — Jaccard Mesafesi (**$d_{\text{set}}$**):**

$$
d_{\text{set}}(S_0, S_1) = 1 - \frac{1}{3} = 1 - 0.33 = 0.67
$$

**Yorum:** Aynı devir adımında Anlam Vektörü yalnızca $d_{\cos} = 0.06$ gibi çok düşük bir sapma ölçerken, Ayrık Kısıt Kümesi $0.67$'lik keskin bir mesafe sıçraması üreterek kural ihlalini görünür kılar.

## 4. Tek Başına Neden Yetersiz?

**Ayrık Kısıt Kümesi**, açıkça tanımlanmış keskin kuralları kusursuz yakalar ancak tek başına kullanıldığında şu iki durumda yetersiz kalır:

- **Makro Konu Kayması (_Silent Drift_):** Bir ajan kâğıt üzerindeki tüm teknik kuralları (`dil: Python`, `harici_kutuphane: yok`) korusa bile görevin genel amacını ve bağlamını adım adım başka bir yöne kaydırabilir; $S_t$ bu makro yön değişimini göremez.

- **Kısıtsız veya Soyut Görevler:** İçinde kesin sayısal sınır veya yasak barındırmayan görevlerde ($S_t = \emptyset$), sistemin tutarlılığını takip edecek bir kısıt bulunmaz.

Bu nedenle `MultiAgent-Logos` projesinde **Ayrık Kısıt Kümesi** ($S_t$), **Anlam Vektörü** ($\mathbf{v}_t$) ile birlikte değerlendirilir. İki bileşenin ürettiği mesafeler **Bileşik Durum Mesafesi (**$D$**)** denkleminde birleştirilerek hem makro konu bütünlüğü hem de mikro kısıt korunumu aynı anda izlenir.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
