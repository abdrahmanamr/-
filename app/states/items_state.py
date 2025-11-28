import reflex as rx
import json
import uuid
import logging
from app.utils.calculations import (
    custom_round,
    calculate_daily_prorated,
    calculate_daily_by_due_date,
)


class ItemsState(rx.State):
    _items_json: str = rx.LocalStorage("[]", name="items_data")
    search_query: str = ""
    filter_type: str = "all"
    is_dialog_open: bool = False
    editing_item_id: str | None = None
    form_name: str = ""
    form_amount: float = 0.0
    form_period: str = "monthly"
    form_type: str = "expense"
    form_notes: str = ""
    form_debt_from: str = ""
    form_due_date: str = ""
    form_priority: int = 1

    @rx.var
    def items(self) -> list[dict[str, str | float | int | bool]]:
        try:
            if not self._items_json:
                return []
            data = json.loads(self._items_json)
            return sorted(data, key=lambda x: int(x.get("priority", 999)))
        except Exception as e:
            logging.exception(f"Error parsing items json: {e}")
            return []

    def _save_items(self, items_list: list[dict[str, str | float | int | bool]]):
        try:
            self._items_json = json.dumps(items_list)
        except Exception as e:
            logging.exception(f"Error saving items json: {e}")
            rx.toast("Error saving data locally")

    @rx.var
    def filtered_items(self) -> list[dict[str, str | float | int | bool]]:
        try:
            items = self.items
            filtered = []
            query = self.search_query.lower() if self.search_query else ""
            for item in items:
                if self.filter_type != "all" and item.get("type") != self.filter_type:
                    continue
                if query:
                    name = str(item.get("name", "")).lower()
                    notes = str(item.get("notes", "")).lower()
                    if query not in name and query not in notes:
                        continue
                filtered.append(item)
            return filtered
        except Exception as e:
            logging.exception(f"Error filtering items: {e}")
            return []

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_filter_type(self, value: str):
        self.filter_type = value

    @rx.event
    def open_add_dialog(self):
        self.editing_item_id = None
        self.form_name = ""
        self.form_amount = 0.0
        self.form_period = "monthly"
        self.form_type = "expense"
        self.form_notes = ""
        self.form_debt_from = ""
        self.form_due_date = ""
        self.form_priority = len(self.items) + 1
        self.is_dialog_open = True

    @rx.event
    def open_edit_dialog(self, item: dict):
        self.editing_item_id = str(item["id"])
        self.form_name = str(item["name"])
        self.form_amount = float(item["amount"])
        self.form_period = str(item["period"])
        self.form_type = str(item["type"])
        self.form_notes = str(item.get("notes", ""))
        self.form_debt_from = str(item.get("debt_from", ""))
        self.form_due_date = str(item.get("due_date", ""))
        self.form_priority = int(item.get("priority", 1))
        self.is_dialog_open = True

    @rx.event
    def close_dialog(self):
        self.is_dialog_open = False

    @rx.event
    def save_item(self):
        try:
            if not self.form_name or self.form_amount <= 0:
                return rx.toast("Please fill in all required fields")
            items = self.items
            item_data = {
                "name": self.form_name,
                "amount": self.form_amount,
                "period": self.form_period,
                "type": self.form_type,
                "notes": self.form_notes,
                "debt_from": self.form_debt_from,
                "due_date": self.form_due_date,
                "priority": self.form_priority,
                "active": True,
                "current_balance": 0.0,
            }
            if self.editing_item_id:
                new_items = []
                for item in items:
                    if item["id"] == self.editing_item_id:
                        updated_item = item.copy()
                        updated_item.update(item_data)
                        if "current_balance" in item:
                            updated_item["current_balance"] = item["current_balance"]
                        new_items.append(updated_item)
                    else:
                        new_items.append(item)
                self._save_items(new_items)
                rx.toast("Item updated successfully")
            else:
                item_data["id"] = str(uuid.uuid4())
                item_data["current_balance"] = 0.0
                items.append(item_data)
                self._save_items(items)
                rx.toast("Item created successfully")
            self.is_dialog_open = False
        except Exception as e:
            logging.exception(f"Error in save_item: {e}")
            rx.toast("An error occurred while saving the item.")

    @rx.event
    def delete_item(self, item_id: str):
        try:
            items = [i for i in self.items if i["id"] != item_id]
            self._save_items(items)
            rx.toast("Item deleted")
        except Exception as e:
            logging.exception(f"Error in delete_item: {e}")
            rx.toast("Error deleting item.")

    @rx.event
    def toggle_item_active(self, item_id: str):
        try:
            items = self.items
            for item in items:
                if item["id"] == item_id:
                    item["active"] = not item.get("active", True)
            self._save_items(items)
        except Exception as e:
            logging.exception(f"Error in toggle_item_active: {e}")
            rx.toast("Error updating item status.")

    @rx.event
    def reorder_items_drag(self, dragged_id: str, target_id: str):
        try:
            if dragged_id == target_id:
                return
            items = self.items
            source_idx = -1
            target_idx = -1
            for i, item in enumerate(items):
                if item["id"] == dragged_id:
                    source_idx = i
                if item["id"] == target_id:
                    target_idx = i
            if source_idx != -1 and target_idx != -1:
                item_to_move = items.pop(source_idx)
                items.insert(target_idx, item_to_move)
                for index, item in enumerate(items):
                    item["priority"] = index + 1
                self._save_items(items)
        except Exception as e:
            logging.exception(f"Error in reorder_items_drag: {e}")
            rx.toast("Error reordering items.")

    @rx.event
    def update_form_field(self, field: str, value: str | float | int):
        try:
            if field == "name":
                self.form_name = str(value)
            elif field == "amount":
                try:
                    self.form_amount = float(value)
                except ValueError as e:
                    logging.exception(f"Error parsing amount: {e}")
                    self.form_amount = 0.0
            elif field == "period":
                self.form_period = str(value)
            elif field == "type":
                self.form_type = str(value)
            elif field == "notes":
                self.form_notes = str(value)
            elif field == "debt_from":
                self.form_debt_from = str(value)
            elif field == "due_date":
                self.form_due_date = str(value)
            elif field == "priority":
                try:
                    self.form_priority = int(value)
                except ValueError as e:
                    logging.exception(f"Error parsing priority: {e}")
                    self.form_priority = 1
        except Exception as e:
            logging.exception(f"Error in update_form_field: {e}")
            rx.toast("Invalid input.")

    @rx.var
    def total_required_today(self) -> int:
        try:
            total = 0.0
            for item in self.items:
                if item.get("active", True):
                    if item.get("type") == "debt" and item.get("due_date"):
                        daily = calculate_daily_by_due_date(
                            float(item.get("amount", 0)),
                            float(item.get("current_balance", 0)),
                            item.get("due_date", ""),
                        )
                    else:
                        daily = calculate_daily_prorated(
                            float(item.get("amount", 0)), item.get("period", "monthly")
                        )
                    total += daily
            return custom_round(total)
        except Exception as e:
            logging.exception(f"Error calculating total_required_today: {e}")
            return 0

    @rx.var
    def total_savings_balance(self) -> int:
        try:
            total = sum(
                (
                    float(i.get("current_balance", 0))
                    for i in self.items
                    if i.get("type") == "saving"
                )
            )
            return int(total)
        except Exception as e:
            logging.exception(f"Error calculating total_savings_balance: {e}")
            return 0

    @rx.var
    def total_debts_remaining(self) -> int:
        try:
            total = 0.0
            for i in self.items:
                if i.get("type") == "debt":
                    amount = float(i.get("amount", 0))
                    paid = float(i.get("current_balance", 0))
                    total += amount - paid
            return int(total)
        except Exception as e:
            logging.exception(f"Error calculating total_debts_remaining: {e}")
            return 0

    @rx.var
    def formatted_required_today(self) -> str:
        return str(self.total_required_today)

    @rx.var
    def formatted_savings_balance(self) -> str:
        return str(self.total_savings_balance)

    @rx.var
    def formatted_debts_remaining(self) -> str:
        return str(self.total_debts_remaining)

    @rx.var
    def formatted_form_amount(self) -> str:
        return str(self.form_amount)

    @rx.var
    def formatted_form_priority(self) -> str:
        return str(self.form_priority)

    @rx.event
    def clear_all(self):
        try:
            self._save_items([])
        except Exception as e:
            logging.exception(f"Error clearing all items: {e}")
            rx.toast("Error clearing data.")

    @rx.event
    def import_items(self, items_list: list):
        try:
            if isinstance(items_list, list):
                self._save_items(items_list)
            else:
                rx.toast("Invalid items format")
        except Exception as e:
            logging.exception(f"Error importing items: {e}")
            rx.toast("Error importing items.")