# AI Customer Ticket Classifier

Türkçe müşteri taleplerini OpenAI Responses API ve `gpt-4.1-mini` ile sınıflandıran Python komut satırı uygulaması. Model kategori, öncelik ve kısa özet üretir. Python seçilen kategoriyi ilgili departmana eşler ve sonucu JSON olarak gösterir.

| Kategori | Departman |
| --- | --- |
| Teslimat | Lojistik |
| Ödeme | Muhasebe |
| Teknik | Teknik Destek |
| Diğer | Müşteri Hizmetleri |

## Kurulum ve çalıştırma

Python 3.10+ ve bir OpenAI API anahtarı gerekir. Anahtarını çalıştırmadan önce kendi ortamında `OPENAI_API_KEY` değişkeni olarak ayarla ve repoya ekleme. Uygulama sınıflandırma için talep metnini OpenAI API’ye gönderir. Denemelerde sentetik talepler kullan.

```sh
python -m pip install -r requirements.txt
python app.py
```

## Örnek

Girdi: `Siparişim üç gündür teslim edilmedi. Durumunu öğrenebilir miyim?`

Temsili çıktı:

```json
{
  "kategori": "Teslimat",
  "oncelik": "Orta",
  "ozet": "Müşteri üç gündür teslim edilmeyen siparişinin durumunu öğrenmek istiyor.",
  "departman": "Lojistik"
}
```
