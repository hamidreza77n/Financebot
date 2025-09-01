from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from datetime import datetime, timedelta

@dataclass
class Asset:
    amount: float
    unit_price: Optional[float] = None  # تومان به ازای واحد

@dataclass
class Investment:
    _assets: Dict[str, Asset] = field(default_factory=dict)
    _history: List[Dict] = field(default_factory=list)

    def add_asset(self, name: str, amount: float, unit_price: float | None = None):
        name = name.lower().strip()
        if name in self._assets:
            self._assets[name].amount += amount
            if unit_price is not None:
                self._assets[name].unit_price = unit_price
        else:
            self._assets[name] = Asset(amount=amount, unit_price=unit_price)
        self._snapshot()

    def update_asset(self, name: str, amount: float | None = None, unit_price: float | None = None):
        name = name.lower().strip()
        if name not in self._assets:
            self._assets[name] = Asset(amount=0.0, unit_price=None)

        if amount is not None:
            self._assets[name].amount = amount
        if unit_price is not None:
            self._assets[name].unit_price = unit_price
        self._snapshot()

    def remove_asset(self, name: str):
        name = name.lower().strip()
        self._assets.pop(name, None)
        self._snapshot()

    def get_assets(self) -> Dict:
        values = {}
        total_value = 0.0
        for n, a in self._assets.items():
            val = (a.amount * a.unit_price) if a.unit_price else a.amount
            values[n] = {
                "amount": a.amount,
                "unit_price": a.unit_price,
                "value": val
            }
            total_value += val

        allocation = {}
        for n, info in values.items():
            allocation[n] = round((info["value"] / total_value * 100), 2) if total_value else 0.0

        return {
            "values": values,
            "total_value": total_value,
            "allocation": allocation
        }

    def get_history(self) -> List[Dict]:
        return list(self._history)

    def get_chart(self, days: int = 30) -> Dict:
        cutoff = datetime.now() - timedelta(days=days)
        points = [p for p in self._history if datetime.fromisoformat(p["timestamp"]) >= cutoff]
        labels = [p["timestamp"] for p in points]

        # سری برای هر دارایی
        series: Dict[str, List[float]] = {}
        for p in points:
            snap = p["snapshot"]  # {name: value}
            for name, value in snap.items():
                series.setdefault(name, []).append(value)
            # پر کردن دارایی‌هایی که در این اسنپ‌شات نیستند با 0
            for name in series.keys():
                if name not in snap:
                    series[name].append(0.0)

        # جمع کل
        total = [sum(p["snapshot"].values()) for p in points]
        return {"labels": labels, "series": series, "total": total}

    # --- Helpers ---
    def _snapshot(self):
        snap: Dict[str, float] = {}
        for n, a in self._assets.items():
            snap[n] = (a.amount * a.unit_price) if a.unit_price else a.amount
        self._history.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "snapshot": snap
        })
