
import can

# Create two virtual CAN nodes
node1 = can.Bus(
    interface="virtual",
    channel="automotive_demo",
    receive_own_messages=False
)

node2 = can.Bus(
    interface="virtual",
    channel="automotive_demo",
    receive_own_messages=False
)

try:
    print("AUTOMOTIVE CAN COMMUNICATION")
    print("----------------------------")

    # NODE 1: Send vehicle speed
    speed = 85

    speed_data = [
        (speed >> 8) & 0xFF,
        speed & 0xFF
    ]

    speed_message = can.Message(
        arbitration_id=0x101,
        data=speed_data,
        is_extended_id=False
    )

    node1.send(speed_message)
    print("\nNode 1: Speed data transmitted")

    # NODE 2: Receive vehicle speed
    received_speed = node2.recv(timeout=2)

    if received_speed is None:
        raise TimeoutError("Speed message not received")

    if received_speed.arbitration_id == 0x101:
        if len(received_speed.data) != 2:
            raise ValueError("Invalid speed data length")

        received_value = (
            (received_speed.data[0] << 8)
            | received_speed.data[1]
        )

        print("Node 2: Received Speed =", received_value, "km/h")

    # NODE 2: Send engine temperature
    temperature = 72.5
    temperature_value = int(temperature * 10)

    temperature_data = [
        (temperature_value >> 8) & 0xFF,
        temperature_value & 0xFF
    ]

    temperature_message = can.Message(
        arbitration_id=0x102,
        data=temperature_data,
        is_extended_id=False
    )

    node2.send(temperature_message)
    print("\nNode 2: Temperature data transmitted")

    # NODE 1: Receive temperature
    received_temperature = node1.recv(timeout=2)

    if received_temperature is None:
        raise TimeoutError("Temperature message not received")

    if received_temperature.arbitration_id == 0x102:
        if len(received_temperature.data) != 2:
            raise ValueError("Invalid temperature data length")

        raw_temperature = (
            (received_temperature.data[0] << 8)
            | received_temperature.data[1]
        )

        print(
            "Node 1: Received Temperature =",
            raw_temperature / 10,
            "°C"
        )

    print("\nCAN Communication Successful!")

except (can.CanError, TimeoutError, ValueError) as error:
    print("Communication Error:", error)

finally:
    node1.shutdown()
    node2.shutdown()
