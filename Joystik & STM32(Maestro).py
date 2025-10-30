import pygame
import serial
import time
import struct

serial_port = 'COM3'
baud_rate = 115200

R2_axis = 5
LX_axis = 0
LY_axis = 1

START_MARKER = b'*'
STOP_MARKER = b'#'

def map_axis_to_byte(value):

    normalized = (value + 1.0) / 2.0
    byte_value = int(normalized * 255)

    return max(0, min(255, byte_value))

def main():
    pygame.init()
    pygame.joystick.init()
    # print("test")

    try:
        if pygame.joystick.get_count() == 0:
            print("no joystick connected")
            return
        
        joystick = pygame.joystick.Joystick(0)
        joystick.init()
        print(f"using connected: {joystick.get_name}")

        ser = serial.serial_for_url(serial_port, baud_rate)
        time.sleep(2)
        print(f"connected to: {serial_port} at {baud_rate} baud ok")

        done = False
        while not done:

            

            pygame.event.pump()

            R2_float = joystick.get_axis(R2_axis)
            LX_float = joystick.get_axis(LX_axis)
            LY_float = joystick.get_axis(LY_axis)
            L2_float = joystick.get_axis(4)
            button_a = joystick.get_button(0)
            button_b = joystick.get_button(1)
            button_x = joystick.get_button(2)
            button_y = joystick.get_button(3)

            coba_axis = joystick.get_axis(2)

            button_lb = joystick.get_button(4)
            button_rb = joystick.get_button(5)
            

            button_select = joystick.get_button(8)
            button_start = joystick.get_button(9)

            button_byte = (button_a << 0) | (button_b << 1) | (button_x << 2) | (button_y << 3) | \
                        (button_lb << 4) | (button_rb << 5) | (button_select << 6) | (button_start << 7)
            
            R2_byte = map_axis_to_byte(R2_float)
            LX_byte = map_axis_to_byte(LX_float)
            LY_byte = map_axis_to_byte(LY_float)
            L2_byte = map_axis_to_byte(L2_float)

            data_payload = struct.pack('B B B B', R2_byte, LX_byte, LY_byte, button_byte)
            data_to_end = START_MARKER + data_payload + STOP_MARKER

            try:
                ser.write(data_to_end)

                print(f"sent: R2={R2_byte} LX={LX_byte} LY={LY_byte} package={bin(button_byte)}")
                
            except serial.serialexcept as e :
                print(f"serial error: {e}")
                done = True


    except serial.serialexcept as e:
        print(f"no joystick connected: {e}")
    except pygame.error as e:
        print(f"pygame error: {e}")
    except Exception as e:
        print(f"Terjadi Kesalahan: {e}")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()
            print("serial port closed")
            pygame.joystick.quit()


        

        
if __name__ == "__main__":
    main()


