import time
from melek_voice import MelekVoice

if __name__ == "__main__":
    print("melek-voice kütüphanesi test ediliyor...")
    
    # Kütüphaneyi varsayılan 'dengeli' (F5 varyasyonu) stili ile başlatıyoruz
    # Modeller paketin kendi assets klasöründen yüklenecektir.
    voice = MelekVoice(voice_style="dengeli", cache_dir="assets/ses_cache_test")
    
    # Test cümlemiz
    cümle = "Merhaba Efendim. Ses sistemim başarıyla kütüphane hâline getirildi."
    
    print(f"Seslendirme yapılıyor (Blocking/Senkron): {cümle}")
    # Seslendirme tamamlanana kadar bloklamak için block=True yapıyoruz
    voice.speak(cümle, block=True)
    
    print("Sıradaki test: Hızlıca ardışık ses gönderme (Asenkron/Kuyruk testi)")
    voice.speak("Kuyruk test ediliyor.")
    voice.speak("İkinci cümle başarıyla kuyruğa alındı ve sırayla çalınacak.")
    
    # Asenkron çalmaların tamamlanması için kısa bir süre bekleyelim
    print("Tüm seslerin tamamlanması bekleniyor...")
    time.sleep(12)
    print("Kütüphane testi başarıyla tamamlandı!")
