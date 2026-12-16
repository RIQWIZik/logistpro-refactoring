"""Модуль расчёта стоимости доставки для компании «ЛогистПро»."""

from typing import Any, Optional
import config


def validate_order(data: Any) -> bool:
    """Проверяет корректность входных данных заказа."""
    if not isinstance(data, dict):
        return False
    if "distance" not in data or "weight" not in data:
        return False

    distance = data["distance"]
    weight = data["weight"]
    if not isinstance(distance, (int, float)) or isinstance(distance, bool):
        return False
    if not isinstance(weight, (int, float)) or isinstance(weight, bool):
        return False
    if distance < 0 or weight < 0:
        return False

    value = data.get("value", 0)
    if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 0:
        return False

    return True


def calculate_base_cost(distance: float) -> float:
    """Рассчитывает базовую стоимость доставки по расстоянию."""
    for limit, price in config.DISTANCE_TIERS:
        if distance <= limit:
            return float(price)
    extra_km = distance - config.DISTANCE_LIMIT_BASE
    return float(config.DISTANCE_BASE_OVER_100 + extra_km * config.PER_KM_OVER_100)


def calculate_weight_surcharge(weight: float) -> float:
    """Рассчитывает надбавку за вес отправления."""
    for limit, surcharge in config.WEIGHT_TIERS:
        if weight <= limit:
            return float(surcharge)
    extra_kg = weight - config.WEIGHT_LIMIT_BASE
    return float(config.WEIGHT_BASE_OVER_20 + extra_kg * config.PER_KG_OVER_20)


def get_type_multiplier(delivery_type: str) -> float:
    """Возвращает коэффициент срочности доставки."""
    return config.DELIVERY_TYPE_MULTIPLIERS.get(
        delivery_type,
        config.DELIVERY_TYPE_MULTIPLIERS[config.DEFAULT_DELIVERY_TYPE],
    )


def calculate_insurance(declared_value: float) -> float:
    """Рассчитывает стоимость страховки с учётом максимального лимита."""
    if declared_value <= 0:
        return 0.0
    insurance = declared_value * config.INSURANCE_RATE
    return min(insurance, float(config.MAX_INSURANCE))


def calc_delivery(data: dict[str, Any]) -> Optional[float]:
    """Основная функция расчёта итоговой стоимости доставки в рублях."""
    if not validate_order(data):
        return None

    base = calculate_base_cost(data["distance"])
    weight_extra = calculate_weight_surcharge(data["weight"])
    multiplier = get_type_multiplier(data.get("type", config.DEFAULT_DELIVERY_TYPE))

    total = (base + weight_extra) * multiplier

    if data.get("fragile") is True:
        total += config.FRAGILE_SURCHARGE

    total += calculate_insurance(data.get("value", 0))
    total = max(total, float(config.MIN_DELIVERY_COST))

    return round(total, 2)


def calculate(data: dict[str, Any]) -> Optional[float]:
    """Псевдоним для обратной совместимости со старым кодом."""
    return calc_delivery(data)


def format_result(cost: Optional[float]) -> str:
    """Форматирует результат расчёта для вывода пользователю."""
    if cost is None:
        return "error: invalid input"
    return f"{cost} rub"


if __name__ == "__main__":
    sample_orders = [
        {"distance": 5, "weight": 0.5, "type": "standard"},
        {"distance": 25, "weight": 3, "type": "express"},
        {"distance": 150, "weight": 25, "type": "same_day", "fragile": True, "value": 10000},
        {"distance": 10, "weight": 1, "type": "standard"},
        {"distance": 50, "weight": 5, "type": "standard"},
        {"distance": 100, "weight": 20, "type": "standard"},
        {"distance": 0, "weight": 0, "type": "standard"},
    ]
    for order in sample_orders:
        print(order, "->", calc_delivery(order))
