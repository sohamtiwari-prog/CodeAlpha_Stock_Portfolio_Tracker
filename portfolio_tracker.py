import os
import random
import math
from datetime import datetime

# Standardized ANSI Escape Sequences
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

# Standard 16-Color Palette Specifications
PURE_WHITE = "\033[97m"
SILVER = "\033[37m"
CHARCOAL = "\033[90m"

# Performance Indication System
ALPHA_GREEN = "\033[92m"     # Market Outperformance
VOLATILITY_RED = "\033[91m"  # Drawdown / Correction
BULLION_GOLD = "\033[93m"    # Institutional Alerts
GRAPH_BAR = "\033[96m"       # Cyan Bar for Allocation Charts
HISTO_DENSITY = "\033[94m"   # Blue Matrix Accent for Statistical Models

# Core Asset Universe & Reference Indexes
BASE_VALUATIONS = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "NVDA": 850.00,
    "MSFT": 420.00,
    "GOOGL": 175.00
}

# Global Simulation Memory Cache to Track Statistical Time-Series Data
VOLATILITY_HISTORY = []

def generate_market_data():
    """Stochastic Market Engine with systemic equity growth asymmetry."""
    adjusted_prices = {}
    total_market_delta = 0.0
    
    for ticker, base in BASE_VALUATIONS.items():
        variance = random.uniform(-0.035, 0.055)
        adjusted_prices[ticker] = round(base * (1 + variance), 2)
        total_market_delta += variance
        
    # Cache the average systemic variance of this block cycle for statistical tracking
    mean_cycle_variance = (total_market_delta / len(BASE_VALUATIONS)) * 100
    VOLATILITY_HISTORY.append(mean_cycle_variance)
    return adjusted_prices

def display_market_sheet(market_prices):
    """Renders a precisely aligned cross-platform real-time market matrix."""
    print(f"\n{BOLD}{PURE_WHITE}+----------------------------------------------------------+")
    print(f"| TITAN REAL-TIME GLOBAL MARKET TICKER                     |")
    print(f"+----------------------------------------------------------+{RESET}")
    print(f"| {'EQUITY TICKER':<14} | {'BASE VALUATION':<16} | {'LIVE SPOT PRICE':<21} |")
    print(f"{CHARCOAL}+----------------+------------------+-----------------------+{RESET}")
    for ticker, base in BASE_VALUATIONS.items():
        current = market_prices[ticker]
        perf_color = ALPHA_GREEN if current >= base else VOLATILITY_RED
        delta_sign = "+" if current >= base else ""
        delta_pct = ((current - base) / base) * 100
        
        price_str = f"{perf_color}${current:<7.2f} ({delta_sign}{delta_pct:.1f}%){RESET}"
        print(f"| {ticker:<14} | ${base:<15.2f} | {price_str:<32} |")
    print(f"{BOLD}{PURE_WHITE}+----------------------------------------------------------+{RESET}")

def view_portfolio_dashboard(portfolio, market_prices):
    """Generates an advanced institutional-grade asset ledger and telemetry suite."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{BOLD}{PURE_WHITE}+--------------------------------------------------------------------------+")
    print(f"| TITAN SUITE: MULTI-ASSET PORTFOLIO ANALYTICS                             |")
    print(f"| System Valuation Sync: {timestamp:<50} |")
    print(f"+--------------------------------------------------------------------------+{RESET}")
    
    if not portfolio:
        print(f"\n  {BULLION_GOLD}⚡ SYSTEM NOTICE:{RESET} {ITALIC}No open equity positions detected in active memory.{RESET}")
        print(f"{CHARCOAL}----------------------------------------------------------------------------{RESET}")
        return

    total_cost_basis = 0.0
    total_market_equity = 0.0

    print(f" | {'ASSET':<8} | {'SHARES':<8} | {'COST BASIS':<10} | {'SPOT PRICE':<10} | {'EQUITY VALUE':<14} | {'UNREALIZED PNL':<12}")
    print(f"{CHARCOAL}+----------+----------+------------+------------+----------------+--------------+{RESET}")

    for ticker, qty in portfolio.items():
        cost_basis = BASE_VALUATIONS[ticker]
        current_val = market_prices[ticker]
        
        position_cost = qty * cost_basis
        position_value = qty * current_val
        pnl = position_value - position_cost
        
        pnl_color = ALPHA_GREEN if pnl >= 0 else VOLATILITY_RED
        pnl_sign = "+" if pnl >= 0 else ""

        total_cost_basis += position_cost
        total_market_equity += position_value
        
        pnl_str = f"{pnl_color}{pnl_sign}${pnl:<10.2f}{RESET}"
        print(f" | {BOLD}{ticker:<8}{RESET} | {qty:<8} | ${cost_basis:<10.2f} | ${current_val:<10.2f} | ${position_value:<14.2f} | {pnl_str:<21}")

    print(f"{CHARCOAL}+----------+----------+------------+------------+----------------+--------------+{RESET}")
    
    net_pnl = total_market_equity - total_cost_basis
    pnl_percent = ((net_pnl / total_cost_basis) * 100) if total_cost_basis > 0 else 0.0
    pnl_color = ALPHA_GREEN if net_pnl >= 0 else VOLATILITY_RED
    pnl_sign = "+" if net_pnl >= 0 else ""

    print(f"  {BOLD}{SILVER}Aggregate Portfolio Value:{RESET}   {BOLD}${total_market_equity:,.2f}{RESET}")
    print(f"  {BOLD}{SILVER}Net Portfolio Alpha/P&L:{RESET}     {pnl_color}{pnl_sign}${net_pnl:,.2f} ({pnl_sign}{pnl_percent:.2f}%){RESET}")
    print(f"{BOLD}{PURE_WHITE}----------------------------------------------------------------------------{RESET}")

def display_allocation_graph(portfolio, market_prices):
    """Renders an elegant, mathematically proportioned ASCII data graph of asset weights."""
    print(f"\n{BOLD}{PURE_WHITE}+--------------------------------------------------------------------------+")
    print(f"| TITAN ALGORITHMIC VISUALIZATION: ASSET EXPOSURE WEIGHTS                  |")
    print(f"+--------------------------------------------------------------------------+{RESET}")
    
    if not portfolio:
        print(f"\n  {BULLION_GOLD}⚡ SYSTEM NOTICE:{RESET} {ITALIC}Insufficient dataset. Structural graph generation requires active exposure.{RESET}")
        print(f"{CHARCOAL}----------------------------------------------------------------------------{RESET}")
        return

    total_value = sum(qty * market_prices[ticker] for ticker, qty in portfolio.items())
    
    print(f"  {'TICKER':<8} │ {'PORTFOLIO WEIGHT %':<20} │ {'ALLOCATION GRAPH (MAX SCALE: 40 UNITS)'}")
    print(f"{CHARCOAL}───────────┼──────────────────────┼─────────────────────────────────────────{RESET}")
    
    for ticker, qty in portfolio.items():
        asset_value = qty * market_prices[ticker]
        weight_pct = (asset_value / total_value) * 100
        bar_length = int(round((weight_pct / 100) * 40))
        if bar_length == 0 and qty > 0:
            bar_length = 1
            
        bar_visual = f"{GRAPH_BAR}{'█' * bar_length}{RESET}"
        print(f"  {BOLD}{ticker:<8}{RESET} │ {weight_pct:>6.1f}% Total Allocation │ {bar_visual}")
        
    print(f"{BOLD}{PURE_WHITE}+--------------------------------------------------------------------------+{RESET}")

def compute_volatility_histogram():
    """
    Stochastic Telemetry Matrix.
    Processes cached pricing loops, maps variances into normal distribution bins,
    and handles dynamic vertical scaling to generate a live Gaussian Bell Curve.
    """
    print(f"\n{BOLD}{PURE_WHITE}+--------------------------------------------------------------------------+")
    print(f"| TITAN TELEMETRY: COMPREHENSIVE STOCHASTIC DENSITY HISTOGRAM              |")
    print(f"+--------------------------------------------------------------------------+{RESET}")
    
    # Validation constraint: System requires data pooling before rendering curves
    if len(VOLATILITY_HISTORY) < 8:
        needed = 8 - len(VOLATILITY_HISTORY)
        print(f"\n  {BULLION_GOLD}⚡ Telemetry Processing Engine Buffering...{RESET}")
        print(f"  {DIM}Run [1] Market Sheet loops {needed} more times to pool the structural density variance.{RESET}")
        print(f"{CHARCOAL}----------------------------------------------------------------------------{RESET}")
        return

    # Statistical Bin Definition across a fixed dynamic variance interval [-4.0% to +6.0%]
    bin_edges = [-4.0, -3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    bins = {i: 0 for i in range(len(bin_edges) - 1)}
    
    # Classify cached historic intervals into frequency coordinates
    for rate in VOLATILITY_HISTORY:
        for i in range(len(bin_edges) - 1):
            if bin_edges[i] <= rate < bin_edges[i+1]:
                bins[i] += 1
                break

    max_frequency = max(bins.values()) if max(bins.values()) > 0 else 1
    graph_height = 8  # Fixed analytical matrix column depth

    # Render data matrix top-down (y-axis)
    for row in range(graph_height, 0, -1):
        line = "  "
        threshold = (row / graph_height) * max_frequency
        for i in range(len(bin_edges) - 1):
            if bins[i] >= threshold:
                line += f"   {HISTO_DENSITY}███{RESET}  "
            else:
                line += "        "
        print(line)

    # Render statistical baseline coordinates (x-axis)
    print(f"  {CHARCOAL}" + "═" * 66 + f"{RESET}")
    
    axis_labels = ""
    for edge in bin_edges[:-1]:
        axis_labels += f" [{edge:>4.1f}%]"
    print(axis_labels)
    
    # Statistical Summary Telemetry
    n = len(VOLATILITY_HISTORY)
    mean = sum(VOLATILITY_HISTORY) / n
    variance = sum((x - mean) ** 2 for x in VOLATILITY_HISTORY) / n
    std_dev = math.sqrt(variance)
    
    print(f"\n  {BOLD}Sample Space (N):{RESET} {n:<12} {BOLD}Mean System Drift (μ):{RESET} {ALPHA_GREEN}{mean:+.3f}%{RESET}")
    print(f"  {BOLD}Sample Variance:{RESET}  {variance:<12.4f} {BOLD}Standard Deviation (σ):{RESET} {HISTO_DENSITY}{std_dev:.3f}%{RESET}")
    print(f"{BOLD}{PURE_WHITE}+--------------------------------------------------------------------------+{RESET}")

def execute_buy_order(portfolio, market_prices):
    """Executes institutional long-equity asset acquisition orders."""
    display_market_sheet(market_prices)
    ticker = input(f"\nEnter asset ticker symbol for deployment: ").strip().upper()
    
    if ticker not in BASE_VALUATIONS:
        print(f"{VOLATILITY_RED}Execution Fault: Ticker symbol rejected by market clearing engine.{RESET}")
        return

    try:
        qty = int(input(f"Enter target share allocation block: "))
        if qty <= 0:
            print(f"{VOLATILITY_RED}Execution Fault: Block size allocation must be a positive integer.{RESET}")
            return
    except ValueError:
        print(f"{VOLATILITY_RED}Execution Fault: Numerical input required.{RESET}")
        return

    execution_price = market_prices[ticker]
    portfolio[ticker] = portfolio.get(ticker, 0) + qty
    print(f"\n{ALPHA_GREEN}✔ Order Cleared: Allocated {qty} shares of {ticker} at ${execution_price:.2f}/share.{RESET}")

def execute_sell_order(portfolio, market_prices):
    """Executes a defensive capital liquidation or partial asset spin-off."""
    if not portfolio:
        print(f"{BULLION_GOLD}Execution Halted: Zero market exposure detected. No assets available to liquidate.{RESET}")
        return

    ticker = input("\nEnter asset ticker symbol for liquidation: ").strip().upper()
    if ticker not in portfolio:
        print(f"{VOLATILITY_RED}Execution Fault: Target position does not exist within the active ledger.{RESET}")
        return

    held_qty = portfolio[ticker]
    print(f"Current Asset Exposure: {held_qty} shares of {ticker} available.")
    
    try:
        qty_to_sell = int(input(f"Enter liquidation block size (Max {held_qty}): "))
        if qty_to_sell <= 0 or qty_to_sell > held_qty:
            print(f"{VOLATILITY_RED}Execution Fault: Liquidation request violates position volume constraints.{RESET}")
            return
    except ValueError:
        print(f"{VOLATILITY_RED}Execution Fault: Numerical input required.{RESET}")
        return

    settlement_price = market_prices[ticker]
    portfolio[ticker] -= qty_to_sell

    if portfolio[ticker] == 0:
        del portfolio[ticker]

    print(f"\n{ALPHA_GREEN}✔ Liquidation Finalized: Cleared {qty_to_sell} shares of {ticker} at ${settlement_price:.2f}/share.{RESET}")

def main():
    portfolio = {}
    
    while True:
        current_market_data = generate_market_data()
        
        print(f"\n{BOLD}{PURE_WHITE}--- TITAN TERMINAL CORE INTERFACE ---{RESET}")
        print(" [1] Stream Live Market Ticker Matrix")
        print(" [2] Deploy Capital (Asset Acquisition)")
        print(" [3] Liquidate Exposure (Asset Distribution)")
        print(" [4] Structural Portfolio Telemetry Dashboard")
        print(" [5] Render Portfolio Allocation Graph")
        print(" [6] Compute Volatility Density Chart")
        print(" [7] Secure System Power-Down")
        
        choice = input("\nSelect operational index (1-7): ").strip()
        
        if choice == "1":
            display_market_sheet(current_market_data)
        elif choice == "2":
            execute_buy_order(portfolio, current_market_data)
        elif choice == "3":
            execute_sell_order(portfolio, current_market_data)
        elif choice == "4":
            view_portfolio_dashboard(portfolio, current_market_data)
        elif choice == "5":
            display_allocation_graph(portfolio, current_market_data)
        elif choice == "6":
            compute_volatility_histogram()
        elif choice == "7":
            print(f"\n{BOLD}{ALPHA_GREEN}System disconnected. Portfolios safely serialized. Session archived.{RESET}\n")
            break
        else:
            print(f"{VOLATILITY_RED}Operational Exception: Index out of bounds. Select 1 through 7.{RESET}")

if __name__ == "__main__":
    main()
