[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Birim Normalize Vektör (Unit Normalized)

Birim normalizasyon, bir vektörün geometrik uzunluğunun (L2 / Öklid normu) 1 olacak şekilde yeniden ölçeklendirilmesi işlemidir. Bunun için vektörün bütün bileşenleri, vektörün kendi uzunluğuna bölünür.

Ham bir vektör hem **yön** hem de **büyüklük** bilgisi taşır. Normalizasyon sonucunda büyüklük 1'e sabitlenir ve vektörün yönü korunur. Böylece elde edilen vektöre **birim vektör** denir.

## Geometrik Anlamı: Birim Hiperküre

Bir vektörün uzunluğu, Öklid normuyla hesaplanır. İki boyutlu bir uzayda bu uzunluk, Pisagor teoremiyle bulunur. Aynı mantık daha yüksek boyutlara da genellenebilir.

Birim vektörlerin geometrik olarak ortak bir özelliği vardır: Hepsinin başlangıç noktası orijin olmak üzere uzunlukları tam olarak 1'dir.

- **2 boyutta:** Birim çember üzerinde bulunurlar.
- **3 boyutta:** Birim kürenin yüzeyinde bulunurlar.
- **Daha yüksek boyutlarda:** Birim hiperkürenin yüzeyinde bulunurlar.

Genel olarak, $d$ boyutlu bir vektörün birim hiperküre üzerinde bulunma koşulu şöyledir:

$$
v_1^2 + v_2^2 + \dots + v_d^2 = 1
$$

Başka bir ifadeyle:

$$
\|\mathbf{v}\|_2 = 1
$$

## Matematiksel Hesaplama

Bir vektörü birim uzunluğa dönüştürmek için iki adım uygulanır:

1. **Vektörün uzunluğunu (L2 normunu) hesaplama:**

   Vektördeki her bileşenin karesi alınır, sonuçlar toplanır ve karekökü hesaplanır.

   $$
   \|\mathbf{v}\|_2 = \sqrt{v_1^2 + v_2^2 + \dots + v_d^2}
   $$

2. **Vektörü normalize etme:**

   Vektörün her bileşeni hesaplanan toplam uzunluğa bölünür.

   $$
   \hat{\mathbf{v}} = \frac{\mathbf{v}}{\|\mathbf{v}\|_2}
   $$

Bu işlem sonucunda yeni vektörün uzunluğu 1 olur:

$$
\|\hat{\mathbf{v}}\|_2 = 1
$$

## Sayısal Örnek ($\mathbb{R}^2$)

İki boyutlu uzayda aşağıdaki vektörü ele alalım:

$$
\mathbf{v} = [3,\; 4]
$$

**1. Uzunluk hesabı:**

$$
\|\mathbf{v}\|_2 = \sqrt{3^2 + 4^2} = \sqrt{9 + 16} = 5
$$

**2. Normalizasyon:**

Vektörün her bileşenini 5'e bölelim:

$$
\hat{\mathbf{v}} = \left[\frac{3}{5}, \frac{4}{5}\right] = [0.60,\; 0.80]
$$

**3. Sonucu doğrulama:**

Yeni vektörün uzunluğunu tekrar hesaplayalım:

$$
\|\hat{\mathbf{v}}\|_2 = \sqrt{0.60^2 + 0.80^2}
$$

$$
= \sqrt{0.36 + 0.64} = \sqrt{1} = 1
$$

Böylece $[3, 4]$ vektörünün yönünü koruyarak uzunluğunu 1'e sabitledik.

## Ölçekleme ve Normalizasyon İlişkisi

Bir vektörün bütün bileşenleri aynı pozitif katsayıyla çarpılırsa vektörün yönü değişmez, yalnızca uzunluğu değişir.

Örneğin:

$$
\mathbf{a} = [3, 4]
$$

$$
\mathbf{b} = [6, 8] = 2\mathbf{a}
$$

Bu iki vektör farklı uzunluklara sahip olsa da aynı yöndedir:

$$
\|\mathbf{a}\|_2 = 5 \qquad \|\mathbf{b}\|_2 = 10
$$

İkisini de normalize ettiğimizde:

$$
\hat{\mathbf{a}} = [0.60, 0.80]
$$

$$
\hat{\mathbf{b}} = [0.60, 0.80]
$$

Aynı yöndeki vektörler, normalizasyon sonrasında aynı birim vektöre dönüşür.

Bu durum normalizasyonun temel özelliğini gösterir: **Vektörün büyüklüğünü değiştirirken yönünü korumak.**

## Projedeki Rolü: Anlam Vektörlerinin Karşılaştırılması

Projemizde kodlayıcı (encoder) modelden elde edilen yoğun vektörler, ajanlar arasındaki anlamsal ilişkileri değerlendirmek için kullanılır. Bu vektörlerin birim normalize edilmesi, karşılaştırma sırasında geometrik büyüklüklerinin etkisini ortadan kaldırarak yalnızca yönlerinin dikkate alınmasını sağlar.

Bu yaklaşımın State Space modülümüzde iki önemli avantajı vardır:

- **Büyüklükten Bağımsız Karşılaştırma:** Ajanlar arası devir sırasında farklı mesajlardan elde edilen kodlanmış vektörlerinin uzunlukları farklı olabilir. Normalizasyon, bu uzunluk farklarının benzerlik skorunu doğrudan etkilemesini önler. Böylece karşılaştırma vektörlerin yönleri üzerinden yapılır. Ancak bu işlem metin uzunluğunu veya üslup farklılıklarını doğrudan ortadan kaldırmaz; yalnızca kodlanmış vektörünün büyüklüğünü etkisiz hâle getirir.

- **Hızlı Kosinüs Mesafesi ($d_{\cos}$) Hesabı:** İki vektör arasındaki kosinüs benzerliği normalde şu formülle hesaplanır:

  $$
  \cos(\theta) = \frac{\mathbf{v}_a \cdot \mathbf{v}_b}{\|\mathbf{v}_a\|_2 \|\mathbf{v}_b\|_2}
  $$

  Her iki vektör de birim normalize edildiğinde payda 1 olur. Böylece kosinüs benzerliği doğrudan skaler çarpıma (dot product) indirgenir. Kosinüs mesafesi de şu şekilde hesaplanabilir:

  $$
  d_{\cos}(\mathbf{v}_a, \mathbf{v}_b) = 1 - (\mathbf{v}_a \cdot \mathbf{v}_b)
  $$

  Bu sayede iki embedding arasındaki anlamsal yakınlığı hesaplamak için doğrudan skaler çarpım kullanılabilir.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
