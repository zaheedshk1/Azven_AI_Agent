from typing import List, Dict, Any
from src.vendor_ai.pricing.pricing_trace_engine import PricingTraceEngine

class ProcurementForecastingEngine:
    def __init__(self):
        self.trace_engine = PricingTraceEngine()

    def forecast_procurement_cost(self, current_total: float, timeline_months: int) -> Dict[str, Any]:
        """
        Forecasts future costs based on inflation and lead-time risks.
        """
        logic = [f"Current total cost: {current_total}"]
        monthly_inflation = 0.008 # 0.8% per month
        
        compounded_inflation = (1 + monthly_inflation) ** timeline_months
        forecasted_total = current_total * compounded_inflation
        
        logic.append(f"Estimated compounded inflation over {timeline_months} months: {round((compounded_inflation-1)*100, 2)}%")
        
        risk_score = 0.2
        if timeline_months > 6:
            risk_score = 0.6
            logic.append("High volatility risk detected for long-term procurement.")

        trace = self.trace_engine.generate_trace(
            "PROCUREMENT_FORECAST",
            "GLOBAL",
            logic,
            {"forecasted_total": forecasted_total, "risk_score": risk_score}
        )

        return {
            "forecasted_total": round(forecasted_total, 2),
            "inflation_percentage": round((compounded_inflation-1)*100, 2),
            "risk_score": risk_score,
            "logic": logic,
            "trace": trace
        }
