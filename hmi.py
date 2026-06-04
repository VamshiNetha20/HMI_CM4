import serial

# UART CONFIG

UART_PORT = "/dev/ttyAMA0"
UART_BAUDRATE = 115200
UART_TIMEOUT = 0.1

# VP ADDRESSES

VP_PAGE_SWITCH = 0x0003
VP_START_STOP = 0x0005

VP_MESSAGE = 0x015F

# UART INIT

def init_uart():

    uart = serial.Serial(
        port=UART_PORT,
        baudrate=UART_BAUDRATE,
        timeout=UART_TIMEOUT
    )

    return uart


# PAGE CHANGE

def change_page(uart, page_id):

    frame = bytes([
        0x5A,
        0xA5,
        0x07,
        0x82,
        0x00,
        0x84,
        0x5A,
        0x01,
        0x00,
        page_id
    ])

    uart.write(frame)


# SEND ASCII TEXT

def send_text(uart, vp_addr, text):

    payload = text.encode("ascii")

    frame = bytearray()

    frame.append(0x5A)
    frame.append(0xA5)

    frame.append(len(payload) + 3)

    frame.append(0x82)

    frame.append((vp_addr >> 8) & 0xFF)
    frame.append(vp_addr & 0xFF)

    frame.extend(payload)

    uart.write(frame)


# READ HMI FRAME

def read_event(uart):

    data = uart.read(64)

    if len(data) < 9:
        return None

    if data[0] != 0x5A:
        return None

    if data[1] != 0xA5:
        return None

    if data[3] != 0x83:
        return None

    vp = (data[4] << 8) | data[5]

    value = (data[7] << 8) | data[8]

    return vp, value
