import time
import uuid
from datetime import datetime


def start_timer():
    """
    Start the timer.

    Returns:
        float: Current time.
    """
    return time.time()


def calculate_latency(start_time):
    """
    Calculate request latency.

    Args:
        start_time (float): Time when request started.

    Returns:
        float: Latency in seconds.
    """
    return round(time.time() - start_time, 3)


def get_timestamp():
    """
    Returns current timestamp.

    Returns:
        str
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def generate_session_id():
    """
    Generate a unique session ID.

    Returns:
        str
    """
    return str(uuid.uuid4())



if __name__ == "__main__":

    start = start_timer()

    time.sleep(2)

    latency = calculate_latency(start)

    print("Timestamp :", get_timestamp())
    print("Session ID:", generate_session_id())
    print("Latency   :", latency, "seconds")