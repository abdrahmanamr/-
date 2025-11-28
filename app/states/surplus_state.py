import reflex as rx
import logging
import json
from datetime import datetime


class SurplusState(rx.State):
    _surplus_val: str = rx.LocalStorage("0", name="surplus_value")
    _surplus_history_json: str = rx.LocalStorage("[]", name="surplus_history")

    @rx.var
    def surplus_amount(self) -> float:
        try:
            return float(self._surplus_val)
        except (ValueError, TypeError) as e:
            logging.exception(f"Error parsing surplus value: {e}")
            return 0.0

    @rx.var
    def formatted_surplus_amount(self) -> str:
        return f"{self.surplus_amount:.2f}"

    @rx.var
    def history(self) -> list[dict]:
        try:
            if not self._surplus_history_json:
                return []
            return json.loads(self._surplus_history_json)
        except Exception as e:
            logging.exception(f"Error loading history: {e}")
            return []

    def _add_history_entry(self, amount: float, type_: str, note: str = ""):
        try:
            history = self.history
            entry = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "amount": amount,
                "type": type_,
                "note": note,
            }
            history.insert(0, entry)
            self._surplus_history_json = json.dumps(history)
        except Exception as e:
            logging.exception(f"Error adding history entry: {e}")

    @rx.event
    def update_surplus(self, new_amount: float):
        try:
            self._surplus_val = str(new_amount)
        except Exception as e:
            logging.exception(f"Error updating surplus: {e}")

    @rx.event
    def add_to_surplus(self, amount: float, note: str = "Manual Add"):
        try:
            current = self.surplus_amount
            self.update_surplus(current + amount)
            self._add_history_entry(amount, "in", note)
            self._surplus_history_json = self._surplus_history_json
            rx.toast(f"Added {amount} to surplus")
        except Exception as e:
            logging.exception(f"Error adding to surplus: {e}")
            rx.toast("Error adding funds")

    @rx.event
    def withdraw_from_surplus(self, amount: float, note: str = "Manual Withdraw"):
        try:
            current = self.surplus_amount
            if current >= amount:
                self.update_surplus(current - amount)
                self._add_history_entry(amount, "out", note)
                self._surplus_history_json = self._surplus_history_json
                rx.toast(f"Withdrew {amount} from surplus")
            else:
                rx.toast("Insufficient surplus balance")
        except Exception as e:
            logging.exception(f"Error withdrawing from surplus: {e}")
            rx.toast("Error withdrawing funds")

    @rx.event
    def clear_all(self):
        self.update_surplus(0.0)
        self._surplus_history_json = "[]"

    @rx.event
    def import_data(self, amount: float, history: list):
        self.update_surplus(amount)
        if isinstance(history, list):
            self._surplus_history_json = json.dumps(history)