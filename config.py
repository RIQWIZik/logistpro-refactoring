# Конфигурация тарифов и лимитов модуля расчёта доставки LogistPro

# Базовая стоимость по расстоянию (в рублях)
DISTANCE_TIERS = (
    (10, 200),
    (50, 350),
    (100, 500),
)
DISTANCE_BASE_OVER_100 = 500
DISTANCE_LIMIT_BASE = 100
PER_KM_OVER_100 = 5

# Надбавка за вес (в рублях)
WEIGHT_TIERS = (
    (1, 0),
    (5, 100),
    (20, 300),
)
WEIGHT_BASE_OVER_20 = 300
WEIGHT_LIMIT_BASE = 20
PER_KG_OVER_20 = 50

# Коэффициенты срочности доставки
DELIVERY_TYPE_MULTIPLIERS = {
    "standard": 1.0,
    "express": 1.5,
    "same_day": 2.0,
}
DEFAULT_DELIVERY_TYPE = "standard"

# Дополнительные услуги и ограничения
FRAGILE_SURCHARGE = 150
INSURANCE_RATE = 0.01
MAX_INSURANCE = 500
MIN_DELIVERY_COST = 300
