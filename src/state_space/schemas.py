from dataclasses import dataclass, field
from typing import Any


@dataclass
class AgentMessage:
    """Orkestratörden 1. katmana  her devir adımında gelen ham mesaj (m_t)."""
    step: int       # Mesajın gönderildiği adımın indeksi
    sender: str     # Mesajı gönderen agent
    receiver: str   # Mesajı alan agent
    content: str    # Ham mesaj

    metadata: dict[str, Any] = field(default_factory=dict) # Bunu anlayamdım kalsın şimdilik


@dataclass
class SystemState:
    """ Her devir adımında sistemin durumunu temsil eden veri yapısı"""
    v_t: list[float]            # Anlam vektörü
    S_t: set[tuple[str, str]]   # Kısıt kümesi: {(anahtar, değer)}
