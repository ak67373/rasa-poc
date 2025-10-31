from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import EventType

class ActionOrderStatus(Action):
    def name(self) -> str:
        return "action_order_status"

    async def run(self, dispatcher: CollectingDispatcher,
                  tracker: Tracker,
                  domain: dict) -> list[EventType]:
        order_id = tracker.get_slot("order_id")
        # Fake backend lookup or call an API
        if order_id:
            dispatcher.utter_message(text=f"Order {order_id} is in transit.")
        else:
            dispatcher.utter_message(text="Please provide your order ID.")
        return []

class ActionEscalate(Action):
    def name(self) -> str:
        return "action_escalate"

    async def run(self, dispatcher: CollectingDispatcher,
                  tracker: Tracker,
                  domain: dict) -> list[EventType]:
        # Send escalation metadata (e.g. intent, BU, user info) via events or logs
        dispatcher.utter_message(text="I'll connect you to a human agent.")
        # Could trigger webhook/event here for Queue service handoff
        return []
