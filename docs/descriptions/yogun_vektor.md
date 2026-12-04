[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Yoğun Vektör (_Dense Vector_)

Yoğun vektör, birbiriyle ilişkili sayısal bileşenlerden oluşan çok boyutlu bir vektörü temsil eder. Makine öğrenmesi ve doğal dil işlemede metinler gibi karmaşık veriler, kodlayıcı (_encoder_) modeller aracılığıyla bu tür vektörlere dönüştürülür.

Örneğin:

$$
\mathbf{v} = [0.041,\; -0.192,\; 0.308,\; \dots]
$$

Yoğun vektörün temel özelliği, bileşenlerinin neredeyse tamamının sıfırdan farklı değerler taşımasıdır. Bu değerler birlikte, temsil edilen verinin sayısal bir gösterimini oluşturur.

## 1. Temel Matematiksel Yapı

Bir vektör, belirli bir sırayla dizilmiş sayısal bileşenlerden oluşur. Genel olarak $d$ boyutlu bir vektör şöyle gösterilir:

$$
\mathbf{v} = [v_1, v_2, \dots, v_d]
$$

Burada:

- **Bileşen (Component):** Vektörü oluşturan her bir sayıdır. Örneğin $v_1$, vektörün ilk bileşenidir.
- **Boyut (Dimension):** Vektörde bulunan toplam bileşen sayısıdır. Örneğin 384 bileşenli bir vektörün boyutu $d=384$ olur.
- **Koordinat:** Vektörün ilgili boyuttaki sayısal değeridir. Her bileşen, vektörün bulunduğu uzaydaki bir koordinatı temsil eder.

### Vektörün Geometrik Anlamı

Bir vektörü geometrik olarak, koordinat sisteminin başlangıç noktası olan orijinden belirli bir noktaya uzanan ok şeklinde düşünebiliriz.

Örneğin:

$$
\mathbf{v} = [3, 2]
$$

Bu vektör, iki boyutlu uzayda $x=3$ ve $y=2$ koordinatlarına sahip noktayı gösterir.

Aynı mantık daha yüksek boyutlara da uygulanır. Örneğin 384 boyutlu bir vektör, 384 koordinatlı bir uzayda tanımlanır. Bu uzayı doğrudan görselleştirmek mümkün olmasa da matematiksel kurallar değişmez.

## 2. Yoğunluk Kavramı

Bir vektörün yoğun veya seyrek olarak adlandırılması, bileşenlerinin ne kadarının sıfırdan farklı değer taşıdığıyla ilgilidir.

### Yoğun Vektör

Bileşenlerinin neredeyse tamamı sıfırdan farklı değerlerden oluşur.

Örneğin:

$$
\mathbf{v} = [0.41,\; -0.23,\; 0.08,\; 0.72]
$$

Bu vektördeki dört bileşenin tamamı sıfırdan farklıdır.

### Seyrek Vektör

Bileşenlerinin büyük çoğunluğu sıfırdır.

Örneğin:

$$
\mathbf{s} = [0,\; 0,\; 0.75,\; 0,\; 0,\; 0.20,\; 0]
$$

Bu vektörde yalnızca iki bileşen sıfırdan farklıdır.

### Aralarındaki Matematiksel Fark

| Özellik                | Yoğun Vektör                       | Seyrek Vektör                           |
| ---------------------- | ---------------------------------- | --------------------------------------- |
| Bileşenlerin çoğunluğu | Sıfırdan farklı                    | Sıfır                                   |
| Sayısal dağılım        | Yaygın                             | Sınırlı                                 |
| Temsil biçimi          | Dağıtık değerler                   | Seçili değerler                         |
| Bellek kullanımı       | Genellikle tüm bileşenler saklanır | Seyrek gösterimle tasarruf sağlanabilir |

Buradaki önemli nokta, yoğunluk kavramının vektörün boyutuyla aynı şey olmamasıdır. İki vektör de 1000 boyutlu olabilir; ancak biri yoğun, diğeri seyrek olabilir.

## 3. Yoğun Vektörlerin Metin Temsilinde Kullanılması

Doğal dil işlemede metinler doğrudan matematiksel işlemlere tabi tutulamaz. Bu nedenle kodlayıcı modeller, metinleri sayısal vektörlere dönüştürür.

Bu işlem sonucunda ortaya çıkan embedding vektörü, modelin eğitim sırasında öğrendiği sayısal temsil uzayında metnin özelliklerini kodlar.

Örneğin:

- "Veriyi bellek dostu sırala."
- "RAM tüketimini düşük tutarak diziyi düzenle."

Bu iki cümle farklı kelimeler içerse de benzer bir niyet ifade eder.

Kodlayıcı model, öğrendiği dil ilişkilerinden yararlanarak bu cümleleri yoğun vektörlerle temsil edebilir.

Bu vektörlerdeki sayılar tek tek "RAM kullanımı", "sıralama" veya "performans" gibi açıkça isimlendirilebilen özelliklere karşılık gelmek zorunda değildir. Anlam bilgisi, çoğunlukla bütün bileşenlerin birlikte oluşturduğu dağıtık temsil içerisinde saklanır.

## 4. Seyrek Vektör ve Yoğun Vektörün Metin Temsilindeki Farkı

Bu iki yaklaşım arasındaki farkı anlamak için klasik kelime tabanlı temsil yöntemleriyle embedding modellerini karşılaştıralım.

**Seyrek Temsil (Bag of Words):**

Sözlükteki her kelime için ayrı bir koordinat oluşturulduğunu varsayalım:

$$
\text{Sözlük} = [\text{veri}, \text{bellek}, \text{RAM}, \text{sırala}, \text{dizi}]
$$

"Veriyi sırala" cümlesi şu şekilde temsil edilebilir:

$$
\mathbf{v}_1 = [1, 0, 0, 1, 0]
$$

"RAM ile diziyi sırala" cümlesi ise:

$$
\mathbf{v}_2 = [0, 0, 1, 1, 1]
$$

Burada koordinatlar, ilgili kelimenin cümlede bulunup bulunmadığını gösterir.

**Yoğun Temsil (Dense Embedding):**

Yoğun embedding yaklaşımında her kelime için ayrı bir koordinat oluşturmak yerine, model metnin tamamını öğrenilmiş sayısal bir uzayda temsil eder.

Örneğin:

$$
\mathbf{e}_1 = [0.21, -0.34, 0.72, \dots]
$$

$$
\mathbf{e}_2 = [0.19, -0.31, 0.69, \dots]
$$

## 5. `MultiAgent-Logos` Projesindeki Rolü ve Sınırı

Projemizde kodlayıcı (_encoder_) modelden elde edilen yoğun vektör, **Anlam Vektörü** ($\mathbf{v}_t$) bileşeninin temelini oluşturur.

Bu bileşen, ajanlar arasındaki mesajların sayısal olarak temsil edilmesini ve sistemin anlamsal bağlamı takip edebilmesini sağlar.

### Avantajı: Bağlamsal Temsil

Ajanlar arası devir sırasında mesajlar farklı kelimelerle veya farklı cümle yapılarıyla yeniden ifade edilebilir. Yoğun embedding temsilleri, yalnızca kelime eşleşmesine bağlı kalmadan bu tür anlamsal ilişkileri yakalamaya yardımcı olur.

Böylece sistem, bir mesajın yalnızca kelimelerine değil, kodlayıcı modelin öğrendiği bağlamsal temsiline de dayanabilir.

### Sınırı: Ayrıntı ve Kısıt Kaybı

Bir metnin tamamını sabit boyutlu tek bir vektörle temsil etmek, metindeki bütün ayrıntıların ayrı ayrı ve eksiksiz korunacağı anlamına gelmez.

Örneğin:

- "Harici kütüphane kullanmadan Python ile hızlı sıralama yaz."
- "NumPy kullanarak Python ile hızlı sıralama yaz."

Bu iki cümle genel olarak benzer bir amaca sahiptir. Ancak aralarındaki **harici kütüphane kullanmama** kısıtı açısından önemli bir fark vardır.

Yoğun vektörler genel anlamsal bağlamı temsil etmekte başarılı olsa da bu tür tekil kuralların korunmasını veya ihlal edilmesini garanti etmez.

Bu nedenle projemizde yoğun vektörü tek başına kullanmak yerine yanına **Ayrık Kısıt Kümesi** ($S_t$) bileşenini ekliyoruz. Böylece:

- **Anlam Vektörü ($\mathbf{v}_t$):** Mesajın genel anlamsal bağlamını temsil eder.
- **Ayrık Kısıt Kümesi ($S_t$):** Mesajdaki açık kuralların ve kısıtların takibini sağlar.

İki bileşen birlikte kullanılarak hem anlamsal bağlamın hem de açık kısıtların sistem içerisinde korunması hedeflenir.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
