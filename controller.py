import pygame
import time

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Tidak ada joystick terdeteksi! Pastikan stik PS5 sudah terhubung via Bluetooth.")
    exit()

js = pygame.joystick.Joystick(0)
js.init()
print(f"Terhubung dengan joystick: {js.get_name()}")

L3_AXIS = 0
LX_AXIS = 1
LY_AXIS = 2
button_R1 = 5
button_L1 = 4

def main():
    pygame.init()
    pygame.joystick.init()
    try:
        while True:
            pygame.event.pump()

            ly_float = js.get_axis(LY_AXIS)
            lx_float = js.get_axis(LX_AXIS)
            r1_pressed = js.get_button(button_R1)
            l1_pressed = js.get_button(button_L1)

            print(f"LY: {ly_float:.2f}, LX: {lx_float:.2f}, R1: {'Pressed' if r1_pressed else 'Released'}, L1: {'Pressed' if l1_pressed else 'Released'}")

            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\nKeluar dari program...")
    finally:
        exit()
        pygame.quit()