"""
날씨 기반 브리핑 메시지 생성 모듈
"""


def make_weather_briefing(weather: dict) -> dict:
    """
    날씨 데이터를 기반으로 사용자에게 전달할 브리핑 메시지 생성
    
    Args:
        weather: get_weather() 함수의 반환값
    
    Returns:
        dict:
            - summary: 요약 문장
            - action_points: 행동 지침 리스트
    """
    temp = weather.get("temp")
    points = []
    
    # 1. 비/눈 알림 (최우선)
    if weather.get("is_snow"):
        points.append("눈이 오고 있습니다. 우산을 챙기시고 미끄럼에 주의하세요.")
    elif weather.get("is_rain"):
        points.append("비가 오고 있습니다. 우산을 꼭 챙기세요.")
    
    # 2. 기온 알림 (폭염/한파)
    if temp is not None:
        if temp >= 30:
            points.append(f"현재 {int(temp)}도로 매우 덥습니다. 얇은 옷과 미니 선풍기를 챙기셨나요?")
        elif temp >= 27:
            points.append(f"현재 {int(temp)}도로 덥습니다. 시원하게 입으시는 게 좋겠어요.")
        elif temp <= -2:
            points.append(f"현재 영하 {abs(int(temp))}도로 매우 춥습니다. 옷을 두껍게 입고 목도리도 챙기세요.")
        elif temp <= 3:
            points.append(f"현재 {int(temp)}도로 쌀쌀합니다. 코트나 패딩을 입으시는 게 좋겠어요.")
    
    # 3. 강수확률 알림
    precip_prob = weather.get("precip_prob", 0.0)
    if precip_prob >= 0.7 and not weather.get("is_rain") and not weather.get("is_snow"):
        points.append(f"강수확률이 {int(precip_prob * 100)}%입니다. 우산을 챙기세요.")
    elif precip_prob >= 0.5 and not weather.get("is_rain") and not weather.get("is_snow"):
        points.append(f"강수확률이 {int(precip_prob * 100)}%입니다. 우산을 챙기시는 게 좋겠어요.")
    
    # 4. 요약 생성
    summary = "오늘의 날씨 정보입니다."
    if weather.get("is_rain") or weather.get("is_snow"):
        summary = "비나 눈이 오는 날이네요. 안전에 유의하세요."
    elif temp is not None and (temp >= 30 or temp <= 0):
        summary = "날씨가 극단적입니다. 건강 관리에 유의하세요."
    elif temp is not None and 15 <= temp <= 25:
        summary = "외출하기 좋은 날씨입니다."
    
    return {"summary": summary, "action_points": points}
