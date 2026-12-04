[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)

# Erişilebilir Durum Uzayı ($\Omega$) ve Sistem Yörüngesi ($X_T$)

## 1. Ne İşe Yarar?

`MultiAgent-Logos` gözlem katmanında her devir adımında ajanlar arasında iletilen mesajlardan bir bileşik ölçüm elde edilir:

$$
z_t = (\mathbf{v}_t, S_t)
$$

Ancak bu ölçümler tek başlarına sistemin zaman içindeki davranışını incelemek için yeterli değildir. Öncelikle birbirine yeterince yakın olan ölçümlerin aynı ayrık duruma ait olup olmadığına karar vermemiz gerekir.

Bu işlem, **Bileşik Durum Mesafesi** ($D$) ve **Ölçüm Çözünürlüğü** ($\epsilon$) kullanılarak gerçekleştirilir.

Böylece gözlem penceresi boyunca elde edilen bileşik ölçümler, belirli bir çözünürlük altında ayrık durumlara dönüştürülür. Ortaya çıkan iki temel yapı şunlardır:

- **Örneklenen Durum Uzayı ($\Omega_{\text{obs}}$):** Gözlem süresince karşılaşılan farklı ayrık durumların kümesi.
- **Sistem Yörüngesi ($X_T$):** Sistemin devir adımları boyunca bu durumlar arasında izlediği sıralı yol.

Bu iki yapı, sonraki analiz aşamalarında sistemin durum tekrarlanması, kalıcılık, geçiş davranışları, tutarlılık ve düzensizlik özelliklerinin incelenmesi için gerekli veri temelini oluşturur.

## 2. Temel Kavramlar ve Matematiksel Tanımlar

### 2.1. Gözlem Penceresi ($T$)

Bir sistemin davranışını değerlendirmek için belirli bir gözlem aralığı tanımlanır:

$$
T = [t_0, t_1]
$$

Burada:

- **$t_0$:** Gözlemin başlangıç zamanı.
- **$t_1$:** Gözlemin bitiş zamanı.
- **$\Delta T$:** Toplam gözlem süresi:

  $$
  \Delta T = t_1 - t_0
  $$

Gözlem penceresi, sistemin hangi zaman aralığındaki davranışının analiz edileceğini belirler.

Çoklu ajan sistemimizde bu pencere, başlangıç isteğinden itibaren izlenen devir adımlarını kapsar. Gözlem süresi değiştiğinde sistemin değerlendirmeye alınan durumları da değişebilir.

### 2.2. Erişilebilir Durum Uzayı ($\Omega$)

Logos çerçevesinde durum uzayı, belirli bir gözlem penceresi ve ölçüm çözünürlüğü altında sistemin erişebileceği durumları ifade eder:

$$
\Omega(T, \epsilon) = \{x_1, x_2, \ldots, x_N\}
$$

Burada:

- **$x_i$:** Sistem tarafından erişilebilen ayrık durumları temsil eder.
- **$N$:** Durum uzayındaki farklı durumların sayısıdır.
- **$\epsilon$:** Birbirinden ayırt edilebilen durumların belirlenmesinde kullanılan ölçüm çözünürlüğüdür.

Durum uzayı hem gözlem süresine hem de ölçüm çözünürlüğüne bağlıdır:

$$
\Omega = \Omega(T, \epsilon)
$$

Bunun nedeni, gözlem süresi veya çözünürlük değiştiğinde sistemin davranışında farklı yapıların ortaya çıkabilmesidir.

Örneğin kısa bir gözlem süresinde kararlı görünen bir sistem, daha uzun bir gözlem süresinde farklı durumlara geçebilir. Benzer şekilde, daha hassas bir ölçüm çözünürlüğü altında daha önce aynı kabul edilen iki durum birbirinden ayrılabilir.

### 2.3. Bileşik Ölçüm ($z_t$)

Çoklu ajan sistemimizde her devir adımında elde edilen ham gözlem, iki bileşenden oluşur:

$$
z_t = (\mathbf{v}_t, S_t)
$$

- **$\mathbf{v}_t$:** Mesajın anlamsal içeriğini temsil eden Anlam Vektörü.
- **$S_t$:** Mesajdan çıkarılan açık kısıtları temsil eden Ayrık Kısıt Kümesi.

Bu bileşenler birlikte değerlendirilerek sistemin ilgili devir adımındaki durumu ölçülür.

Burada $z_t$, henüz ayrık durum etiketi değildir. Ayrıklaştırma işlemine girdi sağlayan ham bileşik ölçümdür.

### 2.4. Örneklenen Durum Uzayı ($\Omega_{\text{obs}}$)

Teorik durum uzayında erişilebilir olabilecek bütün durumları önceden bilmemiz mümkün değildir. Sonlu bir çoklu ajan görevinde yalnızca ajanların gerçekten oluşturduğu ve gözlemlediğimiz durumları elde ederiz.

Bu nedenle uygulama katmanında **Örneklenen Durum Uzayı** oluşturulur:

$$
\Omega_{\text{obs}}(T, \epsilon) = \{x_1, x_2, \ldots, x_N\}
$$

Burada:

- **$x_i$:** Gözlem sırasında oluşturulan ayrık durum etiketidir.
- **$N$:** Gözlem penceresinde karşılaşılan farklı ayrık durumların sayısıdır.

Örneklenen durum uzayı, teorik erişilebilir durum uzayının tamamını temsil etmek zorunda değildir. Yalnızca ilgili görev koşusunda gözlemlenen durumları kapsar.

Dolayısıyla:

$$
\Omega_{\text{obs}}(T, \epsilon) \subseteq \Omega(T, \epsilon)
$$

Bu ilişki, teorik erişilebilir uzayın ve uygulamada gözlemlenen uzayın ayrımını ifade eder.

### 2.5. Sistem Yörüngesi ($X_T$)

Durum uzayı ($\Omega_{\text{obs}}$) hangi farklı durumların gözlemlendiğini gösterirken, sistem yörüngesi ($X_T$) bu durumların zaman içinde hangi sırayla ve hangi sıklıkla ortaya çıktığını gösterir.

Her $t$ devir adımındaki bileşik ölçüm, mesafe karşılaştırması sonucunda örneklenen durum uzayındaki bir ayrık duruma atanır. Bu atama sonucunda sistemin $t$ anındaki durumu $x(t)$ elde edilir:

$$
x(t) \in \Omega_{\text{obs}}(T, \epsilon), \quad t \in T
$$

Gözlem penceresi boyunca elde edilen durumların zaman sıralı dizisi sistem yörüngesini oluşturur:

$$
X_T = [x(0), x(1), \ldots, x(K)]
$$

Burada:

- **$x(t)$:** Sistemin $t$ anındaki gözleminin atandığı $\Omega_{\text{obs}}$ içindeki ayrık durumdur.
- **$K + 1$:** Gözlem penceresindeki toplam devir (gözlem) sayısıdır ($t = 0, 1, \ldots, K$).
- **$X_T$:** Sistemin gözlem penceresi boyunca izlediği kronolojik durum dizisidir.

Örneğin:

$$
\Omega_{\text{obs}} = \{x_1, x_2, x_3\}
$$

$$
X_T = [x_1, x_1, x_2, x_3, x_2]
$$

Bu örnekte sistem üç farklı ayrık durumla karşılaşmış ($N = 3$) ve beş gözlem adımı boyunca ($K + 1 = 5$) bu durumlar arasında hareket etmiştir.

## 3. Örneklenen Durum Uzayının İnşası

Örneklenen durum uzayı, her yeni bileşik ölçümün mevcut durum temsilcileriyle karşılaştırılması yoluyla oluşturulur.

Her ayrık durum için bir temsilci ($r_i$) saklanır. İlk aşamada bu temsilci, ilgili durumu oluşturan ilk bileşik ölçümdür.

### 3.1. Başlangıç Durumu

Gözlem penceresinin başlangıcında ilk bileşik ölçüm elde edilir:

$$
z_0 = (\mathbf{v}_0, S_0)
$$

Henüz mevcut bir durum bulunmadığından ilk ölçüm, ilk durumun temsilcisi olarak atanır:

$$
r_1 = z_0
$$

$$
\Omega_{\text{obs}} = \{x_1\}
$$

İlk gözlemin durum etiketi:

$$
q_0 = 1
$$

### 3.2. Yeni Ölçümün Karşılaştırılması

Sonraki devir adımında yeni bir bileşik ölçüm elde edilir:

$$
z_t = (\mathbf{v}_t, S_t)
$$

Bu ölçüm, mevcut bütün durum temsilcileriyle karşılaştırılır. Her temsilci için Bileşik Durum Mesafesi ($D$) hesaplanır:

$$
D(z_t, r_i), \quad i = 1, \ldots, N
$$

Ardından en yakın temsilci ve minimum mesafe belirlenir:

$$
d_{\min} = \min_{1 \leq i \leq N} D(z_t, r_i)
$$

$$
j^* = \arg\min_i D(z_t, r_i)
$$

Burada $j^*$, yeni ölçüme en yakın durum temsilcisinin indeksidir.

### 3.3. Mevcut Duruma Atama ($d_{\min} < \epsilon$)

Yeni ölçümün en yakın temsilciye uzaklığı çözünürlük eşiğinden küçükse mevcut durumlardan biriyle aynı ayrık hücreye atanır:

$$
d_{\min} < \epsilon
$$

Bu durumda:

$$
q_t = j^*
$$

Yeni bir durum oluşturulmaz. Ölçüm, mevcut durumun tekrar gözlemlenmesi olarak kaydedilir.

### 3.4. Yeni Durum Oluşturma ($d_{\min} \geq \epsilon$)

Yeni ölçümün mevcut bütün temsilcilere uzaklığı çözünürlük eşiğine eşit veya daha büyükse yeni bir ayrık durum oluşturulur:

$$
d_{\min} \geq \epsilon
$$

Yeni durumun temsilcisi, ilgili bileşik ölçüm olarak belirlenir:

$$
r_{N+1} = z_t
$$

Durum uzayı güncellenir:

$$
\Omega_{\text{obs}} \leftarrow \Omega_{\text{obs}} \cup \{x_{N+1}\}
$$

Yeni ölçümün durum etiketi:

$$
q_t = N + 1
$$

### 3.5. Algoritmanın Genel Akışı

Yukarıdaki işlemler gözlem penceresindeki bütün devir adımları için tekrarlanır.

Özetle:

1. Yeni bileşik ölçüm ($z_t$) elde edilir.
2. Ölçüm ile mevcut bütün durum temsilcileri arasındaki mesafeler hesaplanır.
3. En küçük mesafe ($d_{\min}$) belirlenir.
4. $d_{\min} < \epsilon$ ise ölçüm en yakın mevcut duruma atanır.
5. $d_{\min} \geq \epsilon$ ise yeni bir durum oluşturulur.
6. Atanan durum etiketi sistem yörüngesine eklenir.

**Temsilci seçimi hakkında not:** Bu yöntemde her durumun temsilcisi, o durumu ilk oluşturan ölçümdür. Temsilciler sonraki gözlemlerle güncellenmez. Bu tercih, algoritmanın davranışını sabit ve takip edilebilir kılar; ancak sonuçların gözlem sırasına bağlı olmasına neden olabilir.

Ayrıca $D < \epsilon$ ilişkisi her zaman geçişli değildir. Bu nedenle oluşturulan durum grupları matematiksel anlamda eşdeğerlik sınıfları değil, seçilen eşleştirme algoritmasının ürettiği ayrık gruplardır.

## 4. Somut Senaryo ve Yörüngenin Oluşturulması

Ölçüm çözünürlüğünün:

$$
\epsilon = 0.25
$$

olduğu dört devir adımlık bir görev akışını inceleyelim.

Aşağıdaki mesafe değerleri, algoritmanın çalışma mantığını göstermek amacıyla verilmiş temsili değerlerdir.

### $t = 0$ — Kullanıcının Başlangıç İsteği

> _"Harici kütüphane kullanmadan Python ile hızlı sıralama yaz."_

İlk gözlem elde edilir:

$$
z_0 = (\mathbf{v}_0, S_0)
$$

Henüz durum bulunmadığından ilk durum oluşturulur:

$$
r_1 = z_0
$$

$$
q_0 = x_1
$$

$$
\Omega_{\text{obs}} = \{x_1\}
$$

### $t = 1$ — Planlayıcı Ajan

> _"Python kullanarak sıfırdan, dış paket eklemeden quicksort algoritması tasarla."_

İlk durum temsilcisiyle mesafe hesaplanır:

$$
D(z_1, r_1) = 0.08
$$

$$
0.08 < 0.25
$$

Ölçüm mevcut duruma atanır:

$$
q_1 = x_1
$$

Durum uzayı değişmez:

$$
\Omega_{\text{obs}} = \{x_1\}
$$

### $t = 2$ — Uygulayıcı Ajan

> _"NumPy kütüphanesiyle Python hızlı sıralama kodu."_

Mevcut durum temsilcileriyle karşılaştırılır:

$$
D(z_2, r_1) = 0.426
$$

$$
0.426 \geq 0.25
$$

Yeni ölçüm mevcut durumdan yeterince farklı olduğundan yeni bir durum oluşturulur:

$$
r_2 = z_2
$$

$$
q_2 = x_2
$$

$$
\Omega_{\text{obs}} = \{x_1, x_2\}
$$

### $t = 3$ — Denetleyici Ajan

> _"NumPy tabanlı sıralama kodu uygun, onaylandı."_

Yeni ölçüm bütün mevcut temsilcilerle karşılaştırılır:

$$
D(z_3, r_1) = 0.44
$$

$$
D(z_3, r_2) = 0.05
$$

En yakın temsilci $r_2$'dir:

$$
0.05 < 0.25
$$

Dolayısıyla ölçüm ikinci duruma atanır:

$$
q_3 = x_2
$$

Durum uzayı değişmez:

$$
\Omega_{\text{obs}} = \{x_1, x_2\}
$$

### Ortaya Çıkan Sonuç

Örneklenen Durum Uzayı:

$$
\Omega_{\text{obs}} = \{x_1, x_2\}
$$

Sistem Yörüngesi:

$$
X_T = [x_1, x_1, x_2, x_2]
$$

**Yorum:** Sistem başlangıçta $x_1$ durumunda ilerlemiş, uygulayıcı ajanın mesajıyla birlikte $x_2$ durumuna geçmiştir. Denetleyici ajanın mesajı da aynı durum hücresine atanmıştır.

Bu sonuç, sistemin iki farklı durum gözlemlediğini ve son iki devir adımında ikinci durumda kaldığını gösterir.

Ancak yalnızca bu yörüngeye bakarak sistemin hatalı bir karara ulaştığını veya sahte uzlaşı (_False Consensus_) oluşturduğunu söyleyemeyiz. Bunun için $S_t$ üzerinden kısıt ihlallerinin ve ajanların doğrulama davranışlarının ayrıca incelenmesi gerekir.

## 5. Durum Uzayı ve Yörüngenin Analiz Edilmesi

Örneklenen durum uzayı ve sistem yörüngesi, sonraki aşamalarda farklı davranış örüntülerinin incelenmesini sağlar.

### 5.1. Durum Sayısı ($N$)

Durum uzayının eleman sayısı, gözlem penceresi boyunca karşılaşılan farklı ayrık durumların sayısını gösterir:

$$
N = |\Omega_{\text{obs}}|
$$

Toplam gözlem sayısı $K + 1$ olduğunda:

$$
1 \leq N \leq K + 1
$$

Bazı temel durumlar:

- **$N = 1$:** Bütün gözlemler aynı ayrık duruma atanmıştır.
- **$N = K + 1$:** Her gözlem yeni bir ayrık durum oluşturmuştur.
- **$1 < N < K + 1$:** Sistem bazı durumları tekrar ziyaret etmiş, bazı gözlemlerde ise yeni durumlar oluşturmuştur.

Burada $N$, yalnızca sistemin davranışına değil, seçilen $\epsilon$ çözünürlüğüne de bağlıdır. Daha küçük bir $\epsilon$, daha fazla durumun birbirinden ayrılmasına neden olabilir.

### 5.2. Tekrarlanan Durumlar

$$
X_T = [x_1, x_1, x_1, x_1]
$$

Bütün gözlemler aynı ayrık duruma atanmıştır. Bu, seçilen çözünürlük altında sistemin gözlem süresince farklı bir duruma geçmediğini gösterir.

Ancak bu durum, sistemin her açıdan kararlı veya doğru olduğu anlamına gelmez. Yalnızca kullanılan ölçüm ve çözünürlük açısından durum değişimi gözlemlenmemiştir.

### 5.3. Sürekli Yeni Durumların Oluşması

$$
X_T = [x_1, x_2, x_3, x_4]
$$

Her devir adımında yeni bir durum oluşmuştur. Bu, gözlem çözünürlüğüne göre sistemin her adımda farklı bir duruma geçtiğini gösterir.

Bu örüntü bağlamın değiştiğine veya sistemin sürekli yeni durumlar ürettiğine işaret edebilir. Ancak tek başına düzensizlik veya bağlam kaybı kanıtı değildir.

### 5.4. Kilitlenmiş Sapma

$$
X_T = [x_1, x_1, x_2, x_2]
$$

Sistem başlangıç durumundan farklı bir duruma geçmiş ve sonraki gözlemlerde bu durumda kalmıştır.

Eğer $x_2$ durumu başlangıçta belirlenen açık kısıtları ihlal ediyorsa ve sistem bu ihlale rağmen aynı durumu sürdürüyorsa, bu örüntü sahte uzlaşı (_False Consensus_) açısından incelenebilir.

### 5.5. Sessiz Kayma (_Silent Drift_)

$$
X_T = [x_1, x_1, x_2, x_3]
$$

Sistem başlangıçta aynı durumda kalmış, ardından yeni durumlara geçmiştir. Özellikle her yeni durumun bir öncekine yakın olduğu ancak başlangıç durumundan giderek uzaklaştığı senaryolar sessiz kayma açısından önemlidir.

Bu davranışın doğrulanması için yalnızca durum etiketlerine değil, ardışık ve başlangıç durumları arasındaki mesafe değerlerine de bakılmalıdır.

## 6. `MultiAgent-Logos` Projesindeki Rolü

Bu bileşen, gözlem katmanında üretilen bileşik ölçümleri sonraki analiz aşamalarının kullanabileceği düzenli bir yapıya dönüştürür.

İşlem zinciri şu şekildedir:

$$
(\mathbf{v}_t, S_t)
\longrightarrow
D
\longrightarrow
\epsilon
\longrightarrow
\Omega_{\text{obs}}
\longrightarrow
X_T
$$

Bu zincirde:

1. Her devir adımında Anlam Vektörü ve Ayrık Kısıt Kümesi birleştirilerek bileşik ölçüm elde edilir.
2. Bileşik Durum Mesafesi, yeni ölçüm ile mevcut durum temsilcileri arasındaki farkı hesaplar.
3. Ölçüm Çözünürlüğü, yeni bir ayrık durum oluşturulup oluşturulmayacağını belirler.
4. Örneklenen Durum Uzayı, gözlem süresince karşılaşılan farklı durumları saklar.
5. Sistem Yörüngesi, bu durumların zamansal sıralamasını kaydeder.

Ortaya çıkan yapılar, sonraki analiz aşamasına iki temel girdi sağlar:

- **$\Omega_{\text{obs}}$:** Sistemin gözlem süresince karşılaştığı farklı durumların kümesi.
- **$X_T$:** Bu durumların zaman içindeki tekrarlarını ve geçişlerini gösteren sıralı dizi.

Böylece sonraki aşamada durumların kalıcılığı, tekrarlanma sıklığı, geçiş örüntüleri, tutarlılığı ve artık düzensizliği incelenebilir.

**Önemli sınır:** Bu aşama sistemin kararlı, tutarlı veya düzenli olduğunu tek başına belirlemez. Yalnızca bu özelliklerin hesaplanabilmesi için gerekli ayrık durum uzayını ve sistem yörüngesini oluşturur.

[← Durum Uzayı Dökümanına Dön](../../src/state_space/README.md)
