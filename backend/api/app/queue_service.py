import os
from dotenv import load_dotenv
from azure.servicebus import ServiceBusClient, ServiceBusMessage

load_dotenv()

CONNECTION_STR = os.getenv("SERVICE_BUS_CONNECTION_STRING")
QUEUE_NAME = os.getenv("QUEUE_NAME")

servicebus_client = ServiceBusClient.from_connection_string(conn_str=CONNECTION_STR)

def send_to_queue(message_data: dict):
    """Send a message to Azure Service Bus queue"""
    message = ServiceBusMessage(str(message_data))

    with servicebus_client:
        sender = servicebus_client.get_queue_sender(queue_name=QUEUE_NAME)
        with sender:
            sender.send_messages(message)

    print("✅ Message sent to Service Bus Queue")
