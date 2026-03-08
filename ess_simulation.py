"""
AI-Based ESS Optimization Simulation
태양광-ESS 연계 수익 최적화 시뮬레이션

Author: Donghoon Lee
Date: 2026-02
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Tuple, List

# 시스템 파라미터
BATTERY_CAPACITY = 100  # kWh
SOC_MIN = 20  # %
SOC_MAX = 80  # %
C_RATE_MAX = 0.5  # 최대 충방전 속도
CYCLE_LIFE = 3500  # 사이클 수명 (80% SOH)
BATTERY_COST = 50_000_000  # 배터리 비용 (원)

class Battery:
    """ESS 배터리 모델"""
    
    def __init__(self, capacity: float = BATTERY_CAPACITY):
        self.capacity = capacity
        self.soc = 50.0  # 초기 SOC 50%
        self.total_throughput = 0.0
        self.cost_per_cycle = BATTERY_COST / CYCLE_LIFE
    
    def charge(self, power: float, hours: float = 1.0) -> float:
        """충전 (kW)"""
        max_charge = min(
            power,
            (SOC_MAX - self.soc) / 100 * self.capacity / hours,
            self.capacity * C_RATE_MAX
        )
        
        if max_charge > 0:
            energy = max_charge * hours
            self.soc += (energy / self.capacity) * 100
            self.total_throughput += energy
        
        return max_charge * hours
    
    def discharge(self, power: float, hours: float = 1.0) -> float:
        """방전 (kW)"""
        max_discharge = min(
            power,
            (self.soc - SOC_MIN) / 100 * self.capacity / hours,
            self.capacity * C_RATE_MAX
        )
        
        if max_discharge > 0:
            energy = max_discharge * hours
            self.soc -= (energy / self.capacity) * 100
            self.total_throughput += energy
        
        return max_discharge * hours
    
    def get_cycles(self) -> float:
        """총 사이클 수"""
        return self.total_throughput / self.capacity / 2


def simple_rule_strategy(prices: np.ndarray, solar_gen: np.ndarray) -> Tuple[float, float]:
    """
    단순 규칙 기반 전략
    
    Args:
        prices: SMP 가격 배열 (원/kWh)
        solar_gen: 태양광 발전량 배열 (kW)
    
    Returns:
        총 수익, 총 사이클
    """
    battery = Battery()
    total_profit = 0
    
    # 고정 임계값 계산
    price_mean = np.mean(prices)
    price_std = np.std(prices)
    charge_threshold = price_mean - 0.3 * price_std
    discharge_threshold = price_mean + 0.3 * price_std
    
    for h in range(len(prices)):
        price = prices[h]
        solar = solar_gen[h]
        profit = 0
        prev_throughput = battery.total_throughput
        
        # 태양광 발전 처리 (50%만 저장)
        if solar > 0:
            stored = battery.charge(solar * 0.5, hours=1)
            sold = solar - stored / 1.0
            profit += sold * price
        
        # 시장 충방전
        if price < charge_threshold and battery.soc < SOC_MAX - 10:
            charged = battery.charge(30, hours=1)
            profit -= charged * price
        elif price > discharge_threshold and battery.soc > SOC_MIN + 10:
            discharged = battery.discharge(30, hours=1)
            profit += discharged * price
        
        # 배터리 열화 비용
        throughput_increase = battery.total_throughput - prev_throughput
        cycles_increase = throughput_increase / battery.capacity / 2
        degradation_cost = cycles_increase * battery.cost_per_cycle
        
        total_profit += (profit - degradation_cost)
    
    return total_profit, battery.get_cycles()


def ai_optimization_strategy(prices: np.ndarray, solar_gen: np.ndarray) -> Tuple[float, float]:
    """
    AI 최적화 전략 (동적 임계값)
    
    Args:
        prices: SMP 가격 배열 (원/kWh)
        solar_gen: 태양광 발전량 배열 (kW)
    
    Returns:
        총 수익, 총 사이클
    """
    battery = Battery()
    total_profit = 0
    
    for h in range(len(prices)):
        price = prices[h]
        solar = solar_gen[h]
        profit = 0
        prev_throughput = battery.total_throughput
        
        # 향후 24시간 예측 (Perfect Foresight)
        future_window = min(24, len(prices) - h)
        future_prices = prices[h:h+future_window]
        avg_future = np.mean(future_prices)
        max_future = np.max(future_prices)
        
        # 동적 임계값
        charge_threshold = avg_future * 0.85
        discharge_threshold = avg_future * 1.15
        
        # 태양광 발전 처리 (동적)
        if solar > 0:
            if price > max_future * 0.9:
                # 지금이 미래보다 비쌈 → 즉시 판매
                profit += solar * price
            else:
                # 저장 가능하면 저장
                stored = battery.charge(solar, hours=1)
                sold = solar - stored / 1.0
                profit += sold * price
        
        # 시장 충방전
        if price < charge_threshold and battery.soc < SOC_MAX - 5:
            charge_amount = 40 if max_future > price * 1.3 else 25
            charged = battery.charge(charge_amount, hours=1)
            profit -= charged * price
        elif price > discharge_threshold and battery.soc > SOC_MIN + 5:
            discharge_amount = 40 if price > max_future * 0.95 else 25
            discharged = battery.discharge(discharge_amount, hours=1)
            profit += discharged * price
        
        # 배터리 열화 비용
        throughput_increase = battery.total_throughput - prev_throughput
        cycles_increase = throughput_increase / battery.capacity / 2
        degradation_cost = cycles_increase * battery.cost_per_cycle
        
        total_profit += (profit - degradation_cost)
    
    return total_profit, battery.get_cycles()


def main():
    """메인 실행 함수"""
    
    print("="*60)
    print("AI-Based ESS Optimization Simulation")
    print("="*60)
    
    # 예시 데이터 (실제로는 파일에서 로드)
    # 여기서는 간단한 시뮬레이션용 데이터 생성
    hours = 8760
    np.random.seed(42)
    
    # SMP 가격 (평균 110원, 표준편차 23원)
    prices = np.random.normal(110, 23, hours)
    prices = np.clip(prices, 0, 250)
    
    # 0원 스파이크 추가 (10개)
    spike_indices = np.random.choice(hours, 10, replace=False)
    prices[spike_indices] = 0
    
    # 태양광 발전 (낮 시간대만)
    solar_gen = np.zeros(hours)
    for d in range(365):
        for h in range(6, 18):  # 6시~18시
            hour_idx = d * 24 + h
            if hour_idx < hours:
                solar_gen[hour_idx] = np.random.uniform(30, 100)
    
    # 시뮬레이션 실행
    print("\n단순 규칙 기반 전략 실행 중...")
    simple_profit, simple_cycles = simple_rule_strategy(prices, solar_gen)
    
    print("AI 최적화 전략 실행 중...")
    ai_profit, ai_cycles = ai_optimization_strategy(prices, solar_gen)
    
    # 결과 출력
    print("\n" + "="*60)
    print("시뮬레이션 결과")
    print("="*60)
    
    print(f"\n단순 규칙 기반:")
    print(f"  연간 수익: {simple_profit/10000:.1f}만원")
    print(f"  배터리 사이클: {simple_cycles:.1f}회")
    print(f"  배터리 수명: {CYCLE_LIFE/simple_cycles:.1f}년")
    
    print(f"\nAI 최적화:")
    print(f"  연간 수익: {ai_profit/10000:.1f}만원")
    print(f"  배터리 사이클: {ai_cycles:.1f}회")
    print(f"  배터리 수명: {CYCLE_LIFE/ai_cycles:.1f}년")
    
    print(f"\n개선율:")
    improvement = ((ai_profit - simple_profit) / simple_profit * 100)
    cycle_reduction = ((simple_cycles - ai_cycles) / simple_cycles * 100)
    life_extension = (CYCLE_LIFE/ai_cycles) / (CYCLE_LIFE/simple_cycles)
    
    print(f"  수익: +{improvement:.1f}%")
    print(f"  사이클 감소: {cycle_reduction:.1f}%")
    print(f"  수명 연장: {life_extension:.1f}배")
    
    print("\n" + "="*60)


if __name__ == "__main__":
    main()
