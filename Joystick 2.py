import pygame
import struct
import serial
import time

from controller import L3_AXIS

RX_AXIS = 2
LX_AXIS = 1
LY_AXIS = 0

serial_port = 'com3'  
baud_rate = 115200

start_maker = b'*'
end_maker = b'#'

def map_axis_to_byte(value):
    normalized_value = int((value + 1) / 2 * 255)
    return normalized_value

def main():
    pygame.init()
    pygame.joystick.init()

    try:
        if pygame.joystick.get_count() == 0:
            print("Device Tidak Terdeteksi")
            return

        js = pygame.joystick.Joystick(0)
        js.init()
        print(f"Device Terhubung: {js.get_name()}")

        ser= serial.Serial(serial_port, baud_rate, timeout=1)
        time.sleep(2)
        print(f"Terhubung ke port serial: {serial_port} dengan baud rate: {baud_rate}")

        while True:
            pygame.event.pump()

            rx_float = js.get_axis(RX_AXIS)
            ly_float = js.get_axis(LY_AXIS)
            lx_float = js.get_axis(LX_AXIS)
            button_r1 = js.get_button(10)
            button_l1 = js.get_button(9)
            button_x=js.get_button(0)
            button_o=js.get_button(1)
            button_square=js.get_button(2)
            button_triangle=js.get_button(3)
            button_start=js.get_button(6)
            button_select=js.get_button(4)

            button_byte=(button_l1 << 0 | button_r1 << 1 | button_x << 2 | button_o << 3) | \
                        (button_square << 4 | button_triangle << 5 | button_start << 6 | button_select << 7)

            rx_byte = map_axis_to_byte(rx_float)
            ly_byte = map_axis_to_byte(ly_float)
            lx_byte = map_axis_to_byte(lx_float)

            packet = struct.pack('BBBB', rx_byte, ly_byte, lx_byte, button_byte)
            data_send = start_maker + packet + end_maker

            try:
                ser.write(data_send)
                print(f"Data terkirim: RX={rx_byte}, LY={ly_byte}, LX={lx_byte}, Packet={packet}")
            except serial.SerialException as e:
                print(f"Error mengirim data ke serial: {e}")

    except serial.SerialException as e:
        print(f"Error membuka port serial: {e}")
    except pygame.error as e:
        print(f"Error pygame: {e}")
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
    except KeyboardInterrupt:
        print("\nKeluar dari program...")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("Port serial ditutup.")
if __name__ == "__main__":
    main()
