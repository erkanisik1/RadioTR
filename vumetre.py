import random

import numpy as np
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor, QBrush
from PyQt6.QtCore import Qt, QTimer


class VUMeterWidget(QWidget):
    NUM_SEGMENTS = 20
    GREEN_THRESHOLD = 0.6
    YELLOW_THRESHOLD = 0.85

    def __init__(self, device_index=None, vlc_player=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.level_l = 0.0
        self.level_r = 0.0
        self.setMinimumHeight(40)
        self.smoothing_factor = 0.7
        self.vlc_player = vlc_player  # Fallback: VLC'den seviye al
        self.playing = False  # Oynatma durumu

        # PyAudio BAŞLATILMADI - Donmalar önlandi
        self.p = None
        self.stream = None

        # Timer: VLC'den seviye almak için 50ms'de bir
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_from_audio)
        self.timer.start(50)  # 20 Hz

    def set_playing(self, playing: bool):
        """Oynatma durumunu günceller (VU metre canlılığı için)."""
        self.playing = bool(playing)
        if not playing:
            self.update_levels(0.0, 0.0)

    def update_from_audio(self):
        # 1. VLC'den ses seviyesini al (PyAudio gerekmez)
        if self.vlc_player is not None and self.playing:
            try:
                volume = self.vlc_player.audio_get_volume()  # 0..150
                level = max(0.0, min(1.0, float(volume) / 150.0))
                # Oynatma sırasında canlılık ekle (gerçek spektrum yoksa)
                if level > 0.0:
                    flicker = 0.55 + random.random() * 0.45  # 0.55 .. 1.0
                    level = level * flicker
                else:
                    # Volume 0 ama oynatma yapılıyorsa minimal canlılık
                    level = 0.25 + random.random() * 0.25  # 0.25 .. 0.50
                # İki kanala aynı değeri uygula
                self.update_levels(level, level)
                return
            except Exception:
                pass

        # 2. Oynatma bittiyse sıfır
        if not self.playing:
            self.update_levels(0.0, 0.0)

    def update_levels(self, new_level_l, new_level_r):
        # Değerleri [0.0, 1.0] aralığına kısıtla
        new_level_l = max(0.0, min(1.0, float(new_level_l)))
        new_level_r = max(0.0, min(1.0, float(new_level_r)))

        self.level_l = (self.level_l * self.smoothing_factor) + (
            new_level_l * (1 - self.smoothing_factor)
        )
        self.level_r = (self.level_r * self.smoothing_factor) + (
            new_level_r * (1 - self.smoothing_factor)
        )
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        width, height = self.width(), self.height()
        bar_height = (height - 10) / 2
        self._draw_bar(painter, 5, 5, width - 10, bar_height, self.level_l)
        self._draw_bar(
            painter, 5, 10 + bar_height, width - 10, bar_height, self.level_r
        )

    def _draw_bar(self, painter, x, y, width, height, level):
        segment_width = width / self.NUM_SEGMENTS
        for i in range(self.NUM_SEGMENTS):
            seg_x = x + (i * segment_width)
            threshold = (i + 1) / self.NUM_SEGMENTS
            if threshold > self.YELLOW_THRESHOLD:
                color_on = QColor("red")
            elif threshold > self.GREEN_THRESHOLD:
                color_on = QColor("yellow")
            else:
                color_on = QColor("lime")
            color_off = QColor(40, 40, 40)
            painter.setBrush(QBrush(color_on) if level >= threshold else QBrush(color_off))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRect(
                int(seg_x), int(y), int(segment_width * 0.85), int(height)
            )

    def close(self):
        self.timer.stop()
        # PyAudio temizleme yapma (yapmıyoruz, donma önlenir)
        super().close()

    def closeEvent(self, event):
        self.close()
        super().closeEvent(event)

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass
