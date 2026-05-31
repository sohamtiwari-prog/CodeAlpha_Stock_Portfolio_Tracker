# CodeAlpha_Stock_Portfolio_Tracker
Institutional-grade multi-asset portfolio tracker with stochastic volatility telemetry. Built for CodeAlpha Python Programming Internship Task 2


# Multi-Asset Quantitative Portfolio Tracker with Market Telemetry

An advanced, real-time interactive terminal platform engineered in Python for structural multi-asset equity tracking, portfolio allocation analysis, and stochastic volatility modeling. 

Developed as part of a competitive software engineering internship, this project focuses on algorithmic price simulation, dynamic data visualization, and statistical density evaluation without relying on third-party analytical frameworks.

---

## 🔬 Core Engineering & Architectural Features

### 1. Stochastic Market Engine
* Implements a deterministic simulation layer modeling asset price variances via randomized distribution cycles.
* Integrates an engineered systemic growth asymmetry baseline (`-3.5%` to `+5.5%` bounds per block cycle) to capture dynamic real-world pricing trends realistically across reference indexes (`AAPL`, `TSLA`, `NVDA`, `MSFT`, `GOOGL`).

### 2. Multi-Asset Ledger Matrix
* Computes live transactional coordinates including aggregate portfolio value, exact position cost bases, live spot evaluation, and unrealized net alpha (Profit & Loss / P&L calculation metrics).
* Implements precise terminal visual formatting with cross-platform ANSI color configurations for rapid outperformance flags.

### 3. Allocation Topology Visualization
* Renders dynamically proportioned, runtime-calculated ASCII graphs tracking structural asset exposure weights.
* Maps float allocations directly into balanced unit constraints (40-unit maximum scale) to accurately reflect real-time diversification distributions.

### 4. Volatility Density Telemetry
* Features a built-in data pooling cache that accumulates variance trends across active memory cycles.
* Classifies historical drifts into an 11-bin statistical edge matrix (`[-4.0%]` to `[+6.0%]`) to output a dynamic vertical Gaussian Bell Curve representation.
* Computes runtime statistical aggregates including Sample Space ($N$), Mean Drift ($\mu$), Sample Variance ($\sigma^2$), and Standard Deviation ($\sigma$) directly via native arithmetic algorithms.

---

## 🛠️ System Design & Algorithms

This application serves as a demonstration of clean coding principles, data structures optimization, and algorithmic efficiency:
* **Memory Optimization:** Leverages optimized list caching and key-value mapping (dictionaries) to execute time-series tracking at $O(1)$ lookup complexities for core properties.
* **Zero-Dependency Architecture:** Implements advanced analytics and data graphing entirely within Python's standard standard library (`os`, `random`, `math`, `datetime`), demonstrating strict control over resource overhead and core logic.

---

## 🚀 Deployment Instructions

### System Environment Requirements
* Python 3.8 or higher.
* A standard terminal emulator supporting 16-color ANSI escape sequences.

```bash
# Clone the repository
git clone [https://github.com/sohamtiwari-prog/CodeAlpha_Stock_Portfolio_Tracker.git](https://github.com/sohamtiwari-prog/CodeAlpha_Stock_Portfolio_Tracker.git)

# Navigate into the project root directory
cd CodeAlpha_Stock_Portfolio_Tracker

# Execute the application engine
python portfolio_tracker.py
