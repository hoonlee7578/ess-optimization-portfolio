# AI-Based ESS Optimization for Solar-VPP Integration

**태양광-ESS 연계 수익 최적화 AI 모델**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📋 프로젝트 개요

전력거래소(KPX) 실제 SMP 가격 데이터와 기상청 일사량 데이터를 활용하여, AI 기반 ESS 운영 전략으로 태양광 발전 수익을 극대화하는 시뮬레이션 프로젝트입니다.

### 🎯 주요 성과

- **수익 140% 개선**: 단순 규칙 기반(513만원) → AI 최적화(1,231만원)
- **배터리 수명 2.9배 연장**: 6.4년 → 18.6년
- **사이클 66% 감소**: 547회 → 188회
- **4분기 개선율 48.6%**: 0원 스파이크 극단 이벤트 포착

---

## 🔬 방법론

### 데이터
- **SMP 가격**: 한국전력거래소 2025년 전체 데이터 (8,760시간)
- **일사량**: 기상청 서울(108) 측정소 365일 실측 데이터
- **배터리**: 100kWh, DOD 60%, C-rate ≤0.5, 사이클 수명 3,500회

### 핵심 알고리즘: 동적 임계값 의사결정

```python
# 향후 24시간 SMP 가격 예측 기반 동적 임계값
future_prices = predict_smp(current_time, horizon=24)
avg_future = np.mean(future_prices)

charge_threshold = avg_future * 0.85
discharge_threshold = avg_future * 1.15

if current_price < charge_threshold:
    charge_battery()
elif current_price > discharge_threshold:
    discharge_battery()
```

### 비교 대상: 단순 규칙 기반

```python
# 고정 임계값 (연간 평균 기반)
charge_threshold = annual_avg - 0.3 * std
discharge_threshold = annual_avg + 0.3 * std
```

---

## 📊 주요 결과

### 연간 성과 비교

| 지표 | 단순 규칙 | AI 최적화 | 개선율 |
|------|-----------|-----------|--------|
| **연간 수익** | 513만원 | 1,231만원 | **+140%** |
| **배터리 사이클** | 547회 | 188회 | **-66%** |
| **배터리 수명** | 6.4년 | 18.6년 | **+190%** |

### 분기별 성과

| 분기 | 단순 규칙 | AI 최적화 | 개선율 |
|------|-----------|-----------|--------|
| 1Q | 290만원 | 329만원 | 13.4% |
| 2Q | 474만원 | 536만원 | 13.2% |
| 3Q | 387만원 | 419만원 | 8.5% |
| **4Q** | **140만원** | **208만원** | **48.6%** |

### 4분기(겨울철) 특별 성과
- 0원 스파이크 8회 모두 포착
- 평균 일사량 대비 4.4배 높은 시점에서 최대 충전
- 극단 가격 이벤트 대응력 검증

---

## 🛠️ 설치 및 실행

### 요구사항
```bash
pip install -r requirements.txt
```

### 실행
```bash
# 전체 시뮬레이션
python ess_simulation.py

# 결과 시각화
python visualize_results.py
```

---

## 📈 결과 시각화

### 배터리 사용 비교 (0-600 사이클 확대)
![Battery Usage Comparison](results/battery_usage_comparison_v3.png)

### 분기별 수익 비교
![Quarterly Performance](results/quarterly_comparison.png)

### 4분기 상세 분석
![Q4 Analysis](results/q4_detailed_analysis.png)

---

## 💡 핵심 인사이트

### 1. 동적 임계값의 우수성
- 고정 임계값은 시장 변화에 대응 불가
- 미래 예측 기반 의사결정으로 극단 이벤트 포착

### 2. 선택적 충방전
- 작은 차익(<10원) 사이클 대폭 감소
- 큰 기회만 선택적 공략 → 배터리 수명 연장

### 3. 계절별 차별화 전략
- 여름(태양광 과잉): 저가 충전 기회 증가
- 겨울(수요 증가): 고가 방전 기회 증가

---

## 🚀 향후 개선 방향

### Phase 1: 예측 모델 고도화 (3개월)
- [ ] LSTM 기반 SMP 가격 예측 모델 개발
- [ ] 예측 정확도 90% 목표
- [ ] 기상 예보 연계 태양광 발전량 예측

### Phase 2: 실증 테스트 (6개월)
- [ ] 소규모 ESS 파일럿 운영
- [ ] 실측 데이터 vs 시뮬레이션 비교
- [ ] 예측 오차 보정

### Phase 3: VPP 확장 (12개월)
- [ ] 다수 ESS 포트폴리오 최적화
- [ ] 실시간 시장 참여 시스템
- [ ] 클라우드 기반 자동화 플랫폼

---

## 📝 기술 스택

- **언어**: Python 3.8+
- **데이터 분석**: NumPy, Pandas
- **시각화**: Matplotlib
- **최적화**: SciPy
- **예측 (향후)**: TensorFlow/PyTorch (LSTM)

---

## 📄 라이선스

MIT License

---

## 👤 저자

**이동훈 (Donghoon Lee)**
- 배터리 및 에너지 시스템 박사
- 서울대학교 박사후연구원
- Email: donghoonlee@snu.ac.kr
- LinkedIn: [linkedin.com/in/donghoon-lee](https://www.linkedin.com/in/donghoon-lee-00507918b/)

---

## 🙏 Acknowledgments

- 한국전력거래소 (KPX): SMP 가격 데이터
- 기상청: 일사량 실측 데이터
- 엔라이튼: 프로젝트 동기 부여

---

## 📚 참고 자료

이 프로젝트는 **엔라이튼 에너지 R&D팀 지원**을 위해 수행한 포트폴리오 프로젝트입니다.

- VPP(가상발전소) 사업 모델 검증
- AI 기반 ESS 최적화 역량 입증
- 실제 데이터 기반 시뮬레이션 경험

---

**⭐ If you find this project useful, please give it a star!**
