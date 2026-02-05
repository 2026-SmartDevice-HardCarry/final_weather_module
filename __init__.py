# Weather Module
# 다른 프로젝트에서 재사용 가능한 날씨 API 모듈

from .api import get_weather
from .briefing import make_weather_briefing
from .config import WeatherConfig

__version__ = "1.0.0"
__all__ = ["get_weather", "make_weather_briefing", "WeatherConfig"]
