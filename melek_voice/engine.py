import os
import hashlib
import threading
import queue
import time
import pygame
from supertonic import TTS

# Kütüphane klasör yolunu dinamik olarak alalım
PKG_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MODEL_DIR = os.path.join(PKG_DIR, "assets")

class MelekVoice:
    # Kullanıcının F5 tarzı için oluşturduğu özel ayarlar/varyasyonlar
    PRESETS = {
        "yumusak": {"voice_style": "F5", "speed": 0.90, "total_steps": 24},
        "sicak": {"voice_style": "F5", "speed": 0.94, "total_steps": 26},
        "derin": {"voice_style": "F5", "speed": 0.97, "total_steps": 28},
        "zarif": {"voice_style": "F5", "speed": 0.88, "total_steps": 30},
        "dengeli": {"voice_style": "F5", "speed": 0.93, "total_steps": 32},
    }

    def __init__(self, voice_style="dengeli", model_dir=None, cache_dir="assets/ses_cache"):
        """
        Meleğin Ses Telleri (MelekVoice) Motoru
        
        :param voice_style: 'F1'..'F5' veya 'M1'..'M5' ya da hazır presetlerden biri ('yumusak', 'sicak', 'derin', 'zarif', 'dengeli')
        :param model_dir: Özel bir model klasörü belirtilmek istenirse yol bilgisi (Yoksa gömülü modeli kullanır)
        :param cache_dir: Üretilen seslerin önbellekleneceği klasör
        """
        print("[Meleğin Ses Telleri] Ses sistemi hazırlanıyor...")
        
        # Model dizini ayarla
        self.model_dir = model_dir if model_dir else DEFAULT_MODEL_DIR
        self.cache_dir = cache_dir
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # Pygame mixer başlat
        if not pygame.mixer.get_init():
            pygame.mixer.init()
            
        # Supertonic modelini yükle
        print(f"[Meleğin Ses Telleri] Model yükleniyor: {self.model_dir}")
        self.tts = TTS(model_dir=self.model_dir, auto_download=False)
        
        # Tarz ve parametreleri belirle
        self.set_style(voice_style)
        
        # Paralel konuşma isteklerini sırayla çalmak için kuyruk ve işçi thread sistemi
        self.speech_queue = queue.Queue()
        self.worker_thread = threading.Thread(target=self._speech_worker, daemon=True)
        self.worker_thread.start()
        
        print("[Meleğin Ses Telleri] Ses sistemi başarıyla aktif edildi!")

    def set_style(self, voice_style):
        """Ses stilini ve parametrelerini değiştirir"""
        if voice_style in self.PRESETS:
            preset = self.PRESETS[voice_style]
            self.current_style_name = preset["voice_style"]
            self.default_speed = preset["speed"]
            self.default_total_steps = preset["total_steps"]
        else:
            self.current_style_name = voice_style
            self.default_speed = 1.0
            self.default_total_steps = 28 # Varsayılan makul kalite
            
        # Stili modelden yükle
        self.style = self.tts.get_voice_style(voice_name=self.current_style_name)

    def speak(self, text, speed=None, total_steps=None, block=False):
        """
        Metni sese çevirir ve sıraya alarak çalar.
        
        :param text: Söylenecek metin
        :param speed: Konuşma hızı (Belirtilmezse varsayılan stil hızı kullanılır)
        :param total_steps: Flow matching adımı (Belirtilmezse varsayılan stil adımı kullanılır)
        :param block: True ise konuşma bitene kadar programı bekletir (senkron), False ise arka planda çalar (asenkron)
        """
        if not text or not text.strip():
            return
            
        run_speed = speed if speed is not None else self.default_speed
        run_steps = total_steps if total_steps is not None else self.default_total_steps
        
        # Senkron bekleme için event nesnesi
        finished_event = threading.Event() if block else None
        
        # Sıraya ekle
        self.speech_queue.put((text, run_speed, run_steps, finished_event))
        
        # Eğer blocking istenmişse event tetiklenene kadar bekle
        if block and finished_event:
            finished_event.wait()

    def _speech_worker(self):
        """Kuyruktan gelen konuşma isteklerini sırayla işleyen arka plan döngüsü"""
        while True:
            try:
                text, speed, total_steps, finished_event = self.speech_queue.get()
                
                text_clean = text.strip()
                # Metin ve parametre bazlı benzersiz hash (böylece hız değişirse yeni dosya üretilir)
                param_str = f"{text_clean}_{speed}_{total_steps}_{self.current_style_name}"
                text_hash = hashlib.md5(param_str.encode('utf-8')).hexdigest()
                output_file = os.path.join(self.cache_dir, f"{text_hash}.wav")
                
                # Eğer daha önce üretilmemişse yeni ses üret
                if not os.path.exists(output_file):
                    print(f"[Meleğin Ses Telleri] Yeni ses sentezleniyor: '{text_clean}' (Hız: {speed}, Adım: {total_steps})")
                    wav, duration = self.tts.synthesize(
                        text_clean, 
                        voice_style=self.style, 
                        lang="tr", 
                        speed=speed, 
                        total_steps=total_steps
                    )
                    self.tts.save_audio(wav, output_file)
                else:
                    print(f"[Meleğin Ses Telleri] Hazır ses çalınıyor: '{text_clean}'")
                    
                # Sesi pygame ile çal
                pygame.mixer.music.load(output_file)
                pygame.mixer.music.play()
                
                # Çalma işlemi bitene kadar bekle
                while pygame.mixer.music.get_busy():
                    pygame.time.Clock().tick(10)
                    
                pygame.mixer.music.unload()
                
            except Exception as e:
                print(f"[Meleğin Ses Telleri Hatası]: {e}")
                print(f"[Yazılı Çıktı]: {text}")
                
            finally:
                # Bloklama yapan bekleme olayını çöz
                if finished_event:
                    finished_event.set()
                self.speech_queue.task_done()
