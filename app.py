import json
import sys

from openai import OpenAI, OpenAIError


DEPARTMANLAR = {
    "Teslimat": "Lojistik",
    "Ödeme": "Muhasebe",
    "Teknik": "Teknik Destek",
    "Diğer": "Müşteri Hizmetleri",
}
ONCELIKLER = ("Düşük", "Orta", "Yüksek")


def talep_analiz_et(mesaj):
    mesaj = mesaj.strip()
    if not mesaj:
        raise ValueError("Müşteri talebi boş olamaz.")

    client = OpenAI()
    response = client.responses.create(
        model="gpt-4.1-mini",
        instructions=(
            f"Müşteri mesajını sınıflandır. Kategori: {', '.join(DEPARTMANLAR)}. "
            f"Öncelik: {', '.join(ONCELIKLER)}. "
            "Özeti Türkçe ve tek cümle yaz."
        ),
        input=mesaj,
        text={"format": {
            "type": "json_schema",
            "name": "talep_analizi",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "kategori": {"type": "string", "enum": list(DEPARTMANLAR)},
                    "oncelik": {"type": "string", "enum": list(ONCELIKLER)},
                    "ozet": {"type": "string"},
                },
                "required": ["kategori", "oncelik", "ozet"],
                "additionalProperties": False,
            },
        }},
        store=False,
    )

    try:
        sonuc = json.loads(response.output_text)
    except json.JSONDecodeError as hata:
        raise ValueError("Model geçerli bir JSON yanıtı döndürmedi.") from hata

    if (
        not isinstance(sonuc, dict)
        or not isinstance(sonuc.get("kategori"), str)
        or sonuc["kategori"] not in DEPARTMANLAR
        or sonuc.get("oncelik") not in ONCELIKLER
        or not isinstance(sonuc.get("ozet"), str)
        or not sonuc["ozet"].strip()
    ):
        raise ValueError("Model yanıtında eksik veya geçersiz alan var.")

    sonuc["departman"] = DEPARTMANLAR[sonuc["kategori"]]
    return sonuc


def main():
    try:
        mesaj = input("Müşteri talebi: ")
        print(json.dumps(talep_analiz_et(mesaj), ensure_ascii=False, indent=2))
    except ValueError as hata:
        print(f"Hata: {hata}", file=sys.stderr)
        return 1
    except OpenAIError:
        print(
            "Hata: OpenAI isteği başarısız. API anahtarını ve bağlantını kontrol et.",
            file=sys.stderr,
        )
        return 1
    except EOFError:
        print("Hata: Müşteri talebi girilmedi.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
