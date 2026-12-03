# MultiAgent-Logos: Logos Tabanlı Çoklu Ajan Mantıksal Hata Tespit Sistemi

Çoklu ajan mimarilerinde klasik bir çalışma zamanı hatası fırlatmadan ortaya çıkan mantıksal bozulmaları, **Logos Modeli** ile tespit eden pasif gözlem ve analiz sistemidir.

---

## 1. Problem Tanımı ve Hedeflenen Hata Türleri

Çoklu ajan iş akışlarında ajanlar sözdizimsel olarak doğru çıktılar üretse dahi, devir (_handoff_) sırasında görevin özü bozulabilir. Bu proje, sistemi çökertmeyen üç temel **sessiz arıza modunu** yakalamayı hedefler:

- **Sessiz Kayma (_Silent Drift_):** Ardışık ajan geçişlerinde, her adımda tek başına masum görünen küçük anlamsal sapmaların birikerek sistemi başlangıçtaki ana hedeften uzaklaştırması.
- **Sahte Uzlaşı (_False Consensus_):** İki veya daha fazla ajanın başlangıç kurallarıyla çelişen ya da hatalı bir varsayım üzerinde birbirini sorgulamadan onaylaması ve süreci erken kapatması.
- **Bağlam Kaybı (_Handoff Context Loss_):** Bir ajanın çıktısını diğerine devrettiği anda metni özetleme veya yeniden kurgulama sırasında kritik bir kısıtın ya da negatif kuralın düşürülmesi.

---

## 2. Sistem Mimarisi ve Çalışma Mantığı

Sistem, çalışma zamanında ajanların iletişimine müdahale etmeyen **pasif bir gözlem katmanı** olarak çalışır. Gerçek bir devir kopuşunu test edebilmek için ajanlar ortak bir sohbet geçmişini paylaşmaz; merkezi bir **Akış Yöneticisi (_Orchestrator_)** her ajanı yalnızca kendi rol yönergesi ve bir önceki ajanın çıktısıyla **bağlam yalıtımlı (_stateless_)** biçimde çalıştırır:

```text
[Kullanıcı (m_0)] ──► (Durum Çıkarımı: x(0))
       │
       ▼
[Ajan 1: Planlayıcı] ──► (m_1) ──► (Durum Çıkarımı: x(1))
                           │
                           ▼
                    ┌──► [Ajan 2: Uygulayıcı] ──► (m_2) ──► (Durum Çıkarımı: x(2))
                    │                                │
                    │ (Revizyon Geri Bildirimi)      ▼
                    └──────────────────────── [Ajan 3: Denetleyici] ──► (Onay / Bitiş)
```
