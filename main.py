from hmi import *

uart = init_uart()

print("HMI Service Started")

while True:

    event = read_event(uart)

    if event is None:
        continue

    vp, value = event

    print(
        f"VP=0x{vp:04X} "
        f"VALUE=0x{value:04X}"
    )

    if vp == VP_PAGE_SWITCH:

        change_page(uart, 16)

        send_text(
            uart,
            VP_MESSAGE,
            "WELCOME"
        )

    elif vp == VP_START_STOP:

        if value == 0x0001:

            send_text(
                uart,
                VP_MESSAGE,
                "STARTING"
            )

        elif value == 0x0002:

            send_text(
                uart,
                VP_MESSAGE,
                "STOPPING"
            )
