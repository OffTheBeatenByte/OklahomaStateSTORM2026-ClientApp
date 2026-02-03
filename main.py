#! /usr/bin/python3
import time
import sys
import dataclasses

import pygame

pygame.init()
mainFontMedium = pygame.font.SysFont("Mono", 20, bold=True, italic=False)

# Standardized Names
Button = "Button"
Axis = "Axis"
Hat = "Hat"

LeftBumper = "LB"
RightBumper = "RB"
LeftTrigger = "LT"
RightTrigger = "RT"

AButton = "A"
BButton = "B"
XButton = "X"
YButton = "Y"
HomeButton = "HOME"

LeftJoyLeftRight = "LJ_LR"
LeftJoyUpDown = "LJ_UD"
LeftJoyIn = "LJ_IN"
RightJoyLeftRight = "RJ_LR"
RightJoyUpDown = "RJ_UD"
RightJoyIn = "RJ_IN"

DpadLeftRight = "D_LR"
DpadUpDown = "D_UD"

ControllerMappings = {
    "PowerA Core (Plus) Wired Controller": {
        AButton: (Button, 1), BButton: (Button, 2),
        XButton: (Button, 0), YButton: (Button, 3),
        LeftBumper: (Button, 4),  RightBumper: (Button, 5),
        LeftTrigger: (Button, 6), RightTrigger: (Button, 7),
        LeftJoyIn: (Button, 0),  RightJoyIn: (Button, 0),
        HomeButton: (Button, 12), # Capture Button is 13

        LeftJoyLeftRight: (Axis, 0, 1),  LeftJoyUpDown: (Axis, 1, -1),
        RightJoyLeftRight: (Axis, 2, 1), RightJoyUpDown: (Axis, 3, -1),

        DpadLeftRight: (Hat, 0, 0), DpadUpDown: (Hat, 0, 1),
    },
    "Pro Controller": {
        AButton: (Button, 1), BButton: (Button, 0),
        XButton: (Button, 2), YButton: (Button, 3),
        LeftBumper: (Button, 5),  RightBumper: (Button, 6),
        LeftTrigger: (Button, 7), RightTrigger: (Button, 8),
        LeftJoyIn: (Button, 12),  RightJoyIn: (Button, 13),
        HomeButton: (Button, 11),

        LeftJoyLeftRight: (Axis, 0, 1),  LeftJoyUpDown: (Axis, 1, -1),
        RightJoyLeftRight: (Axis, 2, 1), RightJoyUpDown: (Axis, 3, -1),

        DpadLeftRight: (Hat, 0, 0), DpadUpDown: (Hat, 0, 1),
    },
    "Xbox One S Controller": {
        AButton: (Button, 0), BButton: (Button, 1),
        XButton: (Button, 3), YButton: (Button, 4),
        LeftBumper: (Button, 6),  RightBumper: (Button, 7),
        LeftTrigger: (Axis, 4, 1), RightTrigger: (Axis, 5, 1),
        LeftJoyIn: (Button, 13),  RightJoyIn: (Button, 14),
        HomeButton: (Button, 12),

        LeftJoyLeftRight: (Axis, 0, 1),  LeftJoyUpDown: (Axis, 1, -1),
        RightJoyLeftRight: (Axis, 2, 1), RightJoyUpDown: (Axis, 3, -1),

        DpadLeftRight: (Hat, 0, 0), DpadUpDown: (Hat, 0, 1),
    },
    "Xbox 360 Controller": {
        AButton: (Button, 0), BButton: (Button, 1),
        XButton: (Button, 3), YButton: (Button, 2),
        LeftJoyLeftRight: (Axis, 0, 1),  LeftJoyUpDown: (Axis, 1, -1),
        RightJoyLeftRight: (Axis, 3, 1), RightJoyUpDown: (Axis, 4, -1),
        LeftBumper: (Button, 4),  RightBumper: (Button, 5),
        LeftTrigger: (Axis, 4, 1), RightTrigger: (Axis, 5, 1),
    },
    "DualSense Wireless Controller": {
        AButton: (Button, 0), BButton: (Button, 1),
        XButton: (Button, 3), YButton: (Button, 2),
        LeftBumper: (Button, 4),  RightBumper: (Button, 5),
        LeftTrigger: (Axis, 2, 1), RightTrigger: (Axis, 5, 1),
        LeftJoyIn: (Button, 13),  RightJoyIn: (Button, 14),
        HomeButton: (Button, 12),

        LeftJoyLeftRight: (Axis, 0, 1),  LeftJoyUpDown: (Axis, 1, -1),
        RightJoyLeftRight: (Axis, 3, 1), RightJoyUpDown: (Axis, 4, -1),

        DpadLeftRight: (Hat, 0, 0), DpadUpDown: (Hat, 0, 1),
    }
}
@dataclasses.dataclass
class Controller:
    A: bool
    B: bool
    X: bool
    Y: bool
    LB: bool
    RightBumper: bool
    LeftBumper: bool
    RightTrigger: bool
    LeftTrigger: bool
    LeftJoy_LR: int
    LeftJoy_UD: int
    RightJoy_LR: int
    RightJoy_UD: int
    DPad_UD: int
    DPad_LR: int
    home: bool
    
    @staticmethod
    def pollJoy(joystick, input_source):
        name = joystick.get_name()
        controllerMap = ControllerMappings.get(name, ControllerMappings["Pro Controller"])
        source = controllerMap.get(input_source, False)

        if source[0] == Button:
            return joystick.get_button(source[1])

        if source[0] == Axis:
            if (source[2] < 0):
                return joystick.get_axis(source[1]) * -1
            return joystick.get_axis(source[1])

        if source[0] == Hat:
            return joystick.get_hat(source[1])[source[2]]

        print(f"Unable to find source \"{source}\".")
        exit(1)
        
    @classmethod
    def readJoys(self, joysticks):
        rt_trigger, lt_trigger = 0, 0

        for joystick in joysticks.values():
            self.LeftBumper = Controller.pollJoy(joystick, LeftBumper) 
            self.RightBumper = Controller.pollJoy(joystick, RightBumper)

            self.DPad_UD = Controller.pollJoy(joystick, DpadUpDown) + 1
            self.DPad_LR = Controller.pollJoy(joystick, DpadLeftRight) + 1

            self.B = Controller.pollJoy(joystick, BButton)
            self.X = Controller.pollJoy(joystick, XButton)
            self.Y = Controller.pollJoy(joystick, YButton)
            self.A = Controller.pollJoy(joystick, AButton)

            rt_trigger = Controller.pollJoy(joystick, RightTrigger) + 1 
            lt_trigger = Controller.pollJoy(joystick, LeftTrigger) + 1

            self.RightTrigger = int(rt_trigger)
            self.LeftTrigger = int(lt_trigger)
            
            self.LeftJoy_UD = Controller.pollJoy(joystick, LeftJoyUpDown)
            self.LeftJoy_RL = Controller.pollJoy(joystick, LeftJoyLeftRight)
            self.RightJoy_LR = Controller.pollJoy(joystick, RightJoyLeftRight)
            self.RightJoy_UD = Controller.pollJoy(joystick, RightJoyUpDown)
            
            self.home = Controller.pollJoy(joystick, HomeButton)
        return self
    
    def drawController(self):
        surf = pygame.Surface((800, 280))
        surf.fill((0, 0, 0))
        # Draw Left StickM", 40, bo
        pygame.draw.circle(surf, "#FFFFFF", (280, 210), 60)
        pygame.draw.circle(surf, "#000000", (280, 210), 56)
        pygame.draw.circle(surf, "#0F0FDD", (280+self.LeftJoy_RL*30, 210+self.LeftJoy_UD*-30), 25)
        # Draw Right Stick
        pygame.draw.circle(surf, "#FFFFFF", (520, 210), 60)
        pygame.draw.circle(surf, "#000000", (520, 210), 56)
        pygame.draw.circle(surf, "#0F0FDD", (520+self.RightJoy_LR*30, 210+self.RightJoy_UD*-30), 25)
        
        # Draw D-pad
        pygame.draw.rect(surf, "#FFFFFF", (100, 80, 120, 40))
        pygame.draw.rect(surf, "#FFFFFF", (140, 40, 40, 120))
        pygame.draw.rect(surf, "#000000", (102, 82, 116, 36))
        pygame.draw.rect(surf, "#000000", (142, 42, 36, 116))
        if self.DPad_UD == 2:
            pygame.draw.rect(surf, "#0F0FDD", (142, 42, 36, 38))
        elif self.DPad_UD == 0:
            pygame.draw.rect(surf, "#0F0FDD", (142, 120, 36, 38))
        if self.DPad_LR == 2:
            pygame.draw.rect(surf, "#0F0FDD", (180, 82, 38, 36))
        elif self.DPad_LR == 0:
            pygame.draw.rect(surf, "#0F0FDD", (102, 82, 38, 36))
            
        # Draw ABXY / whatever playstation is using buttons
        # We'll use the XBOX color scheme, because we can
        pygame.draw.circle(surf, "#0F0FDD", (640-50, 115), 27) # X
        if not self.X: pygame.draw.circle(surf, "#000000", (640-50, 115), 25)
        pygame.draw.circle(surf, "#DDC80F", (640, 115-50), 27) # Y
        if not self.Y: pygame.draw.circle(surf, "#000000", (640, 115-50), 25)
        pygame.draw.circle(surf, "#DD0F0F", (640+50, 115), 27) # B
        if not self.B: pygame.draw.circle(surf, "#000000", (640+50, 115), 25)
        pygame.draw.circle(surf, "#4DDD0F", (640, 115+50), 27) # A
        if not self.A: pygame.draw.circle(surf, "#000000", (640, 115+50), 25)
        
        # Draw home button
        pygame.draw.rect(surf, "#FFFFFF", (480, 95, 30, 30))
        if not self.home: pygame.draw.rect(surf, "#000000", (480+2, 95+2, 26, 26))
        
        # draw shoulder buttons
        pygame.draw.polygon(surf, "#D0D0D0", ((10, 10), (100, 10), (10, 100))) # L2
        if not self.LeftTrigger-1: pygame.draw.polygon(surf, "#000000", ((12, 12), (95, 12), (12, 95)))
        pygame.draw.polygon(surf, "#D0D0D0", ((790, 10), (700, 10), (790, 100))) # R2
        if not self.RightTrigger-1: pygame.draw.polygon(surf, "#000000", ((788, 12), (705, 12), (788, 95)))
        
        pygame.draw.polygon(surf, "#D0D0D0", ((110, 10), (10, 110), (10, 135), (135, 10))) # L1
        if self.LeftBumper-1: pygame.draw.polygon(surf, "#000000", ((112, 12), (12, 112), (12, 130), (130, 12)))
        pygame.draw.polygon(surf, "#D0D0D0", ((800-110, 10), (800-10, 110), (800-10, 135), (800-135, 10))) # R1
        if self.RightBumper-1: pygame.draw.polygon(surf, "#000000", ((800-112, 12), (800-12, 112), (800-12, 130), (800-130, 12)))
        
        # Draw current text being sent to the robot
        surf.blit(mainFontMedium.render(Controller.serialize(self), True, "#00C624", "#000000"), (200, 10))
        return surf
    
    def serialize(self):
        """If all buttons were active (not possible), it would read:
        ' ' U D L R i g h i g A B X Y ' '
        The single quotes are the Triggers on the outside and the Bumpers on the inside
        U D L R is Up Down Left Right on the D-Pad
        i g is the position of the sticks (see NOTE later)
        h is the home button
        A B X Y are the face buttons
        The analog sticks are represented by having the sticks quantized to the string "0123456789abcdefghijklmnopqrstuvwxyz" (36 possibilities)
        The order of the sticks are horizontal, then vertical
        """
        s = f"{"'" if self.LeftTrigger-1 else " "} {"'" if self.LeftBumper else " "} {"U" if self.DPad_UD == 2 else " "} " \
          + f"{"D" if self.DPad_UD == 0 else " "} {"L" if self.DPad_LR == 0 else " "} {"R" if self.DPad_LR == 2 else " "} " \
          + f"{"0123456789abcdefghijklmnopqrstuvwxyz"[int((self.LeftJoy_RL+1)*18)]} {"0123456789abcdefghijklmnopqrstuvwxyz"[int((self.LeftJoy_UD+1)*17)]} " \
          + f"{"h" if self.home else " "} " \
          + f"{"0123456789abcdefghijklmnopqrstuvwxyz"[int((self.RightJoy_LR+1)*18)]} {"0123456789abcdefghijklmnopqrstuvwxyz"[int((self.RightJoy_UD+1)*17)]} " \
          + f"{"A" if self.A else " "} {"B" if self.B else " "} {"X" if self.X else " "} {"Y" if self.Y else " "} " \
          + f"{"'" if self.RightBumper else " "} {"'" if self.RightTrigger-1 else " "}"
        return s

def remap(ch1, ch2):
    if (ch2 > 0):
        return (int(ch1*63+64), int(ch2*63+192))
    else:
        return (int(ch1*63+64), int(ch2*64+192))
    
joysticks = {}

screen = pygame.display.set_mode((2283, 1440))
clock = pygame.time.Clock()

background_img = pygame.image.load("Background.png")

quit = False
while not quit:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            quit = True
        # Handle hotplugging
        if e.type == pygame.JOYDEVICEADDED:
            joy = pygame.joystick.Joystick(e.device_index)
            joysticks[joy.get_instance_id()] = joy
            print(f"{joy.get_name()}, connencted")
            
        if e.type == pygame.JOYDEVICEREMOVED:
            del joysticks[e.instance_id]
            print(f"{joy.get_name()}, disconnected")

    controls = Controller.readJoys(joysticks)
    
    screen.fill("#8a8a8a")
    screen.blit(background_img, (0, 181))
    
    screen.blit(Controller.drawController(controls), (2283/2-400, 0))
    
    pygame.display.update()
    clock.tick(30)
    
pygame.quit()