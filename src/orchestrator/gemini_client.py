import time
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

load_dotenv()  # .env dosyasındaki anahtarı okur

MODEL = "gemini-3.5-flash-lite"  # ekipte hangi model kullanılıyorsa onu yaz
MAX_RETRIES = 5             # en fazla kaç kez denenecek
RETRY_CODES = {429, 500, 503}  # sadece bu geçici hatalarda tekrar dene

client = genai.Client()  # anahtarı GEMINI_API_KEY'den alır


def ask_gemini(system_prompt: str, message: str) -> str:
    wait = 2  # ilk bekleme süresi (saniye)

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=message,
                config=types.GenerateContentConfig(system_instruction=system_prompt),
            )
            return response.text  # başarılıysa cevabı döndür, döngü biter

        except errors.APIError as e:
            if e.code not in RETRY_CODES or attempt == MAX_RETRIES:
                raise  # kalıcı hata ya da son deneme: hatayı olduğu gibi fırlat

            print(f"[{e.code}] {wait} sn sonra tekrar denenecek ({attempt}/{MAX_RETRIES})")
            time.sleep(wait)  # bekle
            wait *= 2         # bir sonraki bekleme iki katı: 2, 4, 8, 16


if __name__ == "__main__":
    print(ask_gemini("You are a helpful assistant.", "Say 'connection OK' in one sentence."))