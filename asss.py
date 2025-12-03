def filter_signals(signals, min_strength) :
    strength_order = ["HOLD", "BUY", "STRONG_BUY"]
    results = []
    if min_strength not in strength_order:
        return results 
    for signal in signals :
        if signal == "" :
            continue
        parts = signal.split(" | ")
        if len(parts)<3:
            continue
        split_part = parts[0].split(" ")
        if len(split_part) < 2: 
            continue
            
        strength = split_part[0].strip("[]")
        if strength not in strength_order:
            continue


        signal_position = strength_order.index(strength)
        min_position = strength_order.index(min_strength)
        
        if signal_position >= min_position:
            formatted_signal = f"{strength} ({split_part[1]}): {parts[2]}"
            results.append(formatted_signal) 
    return (results)

market_data = [
    "[HOLD] AAPL | 09:30:00 | Awaiting earnings report.",
    "[BUY] TSLA | 09:35:15 | Breaking resistance levels.",
    "[HOLD] GOOGL | 10:00:00 | Market undecided.",
    "",
    "[STRONG_BUY] NVDA | 10:15:00 | AI demand surging.",
    "[STRONG_BUY] AMD | 10:20:00 | Competitor weakness.",
    "[BUY] MSFT | 11:00:45 | Cloud revenue up."
]
actionable_signals = filter_signals(market_data, "BUY")
print(actionable_signals)
urgent_signals = filter_signals(market_data, "STRONG_BUY")
print(urgent_signals)