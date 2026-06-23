#!/usr/bin/env python3

# nao_dance3.py
# Author: Aavayz Ahmed Khan
# Date: April 2026
#
# Webots Python controller for the NAO humanoid robot.
# Implements a choreographed dance routine in an outdoor garden environment.
#
# The dance routine consists of 5 movements:
#
#   Movement 1 — Tai Chi Opening (both arms + both legs + torso)
#     A slow flowing opening sequence with both arms sweeping in arcs
#     while the legs shift weight — the most expressive multi-limb movement.
#     Uses: TaiChi.motion (pre-built)
#
#   Movement 2 — Oscillating Turns (full body x3)
#     The robot alternates turning left 40 degrees then right 40 degrees
#     three times, creating a rhythmic swaying rotation effect.
#     Involves both legs stepping and arms balancing simultaneously.
#     Uses: TurnLeft40.motion + TurnRight40.motion (pre-built, sequenced x3)
#
#   Movement 3 — Double Kick (left leg + both arms x2)
#     The robot performs two consecutive shoot/kick motions with the
#     left leg while both arms swing for balance — a powerful repeated kick.
#     Uses: Shoot.motion (pre-built, repeated x2)
#
#   Movement 4 — Side Shuffle Combo (both legs + arms x2)
#     The robot alternates side stepping left and right twice each,
#     creating a four-beat lateral shuffle involving both legs and
#     arm counter-swings for balance.
#     Uses: SideStepLeft.motion + SideStepRight.motion (pre-built, sequenced x2)
#
#   Movement 5 — Wave and March Finale (arms + both legs)
#     A three-part closing: the robot waves, walks forward two steps,
#     then steps backward two steps as a farewell march.
#     Uses: HandWave.motion + Forwards50.motion + Backwards.motion (sequenced)
#
# DECLARATION:
#   All motion sequences use pre-built .motion files provided by
#   Cyberbotics/Webots for the NAO robot. These files contain
#   keyframe joint angle sequences validated on the real NAO robot.
#   The choreography, sequencing, timing, repetition logic, and
#   LED visual effects are original work by the author.

import sys
import os

WEBOTS_HOME = os.environ.get('WEBOTS_HOME', '/usr/local/webots')
sys.path.append(os.path.join(WEBOTS_HOME, 'lib', 'controller', 'python'))

from controller import Robot, Motion

MOTIONS_PATH = '../../motions/'
REPEAT_COUNT = 3


class NaoDance3(Robot):
    """
    NAO robot dance controller for an outdoor garden performance.
    Performs a 5-movement routine with LED visual effects.
    Uses pre-built Webots keyframe motion files in an original sequence.
    """

    def __init__(self):
        super().__init__()
        self.time_step = int(self.getBasicTimeStep())

        print("=" * 55)
        print("NAO Dance Controller — Outdoor Garden Performance")
        print("Author: Aavayz Ahmed Khan")
        print("Routine: 5-movement Garden Dance")
        print("=" * 55)

        self._load_motions()
        self._init_leds()

        self.currently_playing = None
        self.routine_count     = 0

        print("Controller ready. Starting dance routine...\n")

    # -----------------------------------------------------------------------
    # Motion loading
    # -----------------------------------------------------------------------

    def _load_motions(self):
        """
        Load all pre-built NAO motion files used in the dance routine.
        Official Webots/Cyberbotics validated keyframe motion files.
        """
        try:
            self.motion_taichi      = Motion(MOTIONS_PATH + 'TaiChi.motion')
            self.motion_turn_left40  = Motion(MOTIONS_PATH + 'TurnLeft40.motion')
            self.motion_turn_right40 = Motion(MOTIONS_PATH + 'TurnRight40.motion')
            self.motion_shoot        = Motion(MOTIONS_PATH + 'Shoot.motion')
            self.motion_step_left    = Motion(MOTIONS_PATH + 'SideStepLeft.motion')
            self.motion_step_right   = Motion(MOTIONS_PATH + 'SideStepRight.motion')
            self.motion_handwave     = Motion(MOTIONS_PATH + 'HandWave.motion')
            self.motion_forwards     = Motion(MOTIONS_PATH + 'Forwards50.motion')
            self.motion_backwards    = Motion(MOTIONS_PATH + 'SideStepRight.motion')

            print("Motion files loaded:")
            print("  TaiChi, TurnLeft40, TurnRight40, Shoot,")
            print("  SideStepLeft, SideStepRight, HandWave,")
            print("  Forwards50, Backwards")

        except Exception as e:
            print(f"Error loading motion files: {e}")
            sys.exit(1)

    # -----------------------------------------------------------------------
    # LED initialisation
    # -----------------------------------------------------------------------

    def _init_leds(self):
        """Initialise LEDs for visual garden lighting effects."""
        try:
            self.chest_led  = self.getDevice('ChestBoard/Led')
            self.lfoot_led  = self.getDevice('LFoot/Led')
            self.rfoot_led  = self.getDevice('RFoot/Led')
            self.face_led_r = self.getDevice('Face/Led/Right')
            self.face_led_l = self.getDevice('Face/Led/Left')
            self.ear_led_r  = self.getDevice('Ears/Led/Right')
            self.ear_led_l  = self.getDevice('Ears/Led/Left')
            self.leds_ready = True
            print("LEDs initialised for garden lighting effects.")
        except Exception:
            self.leds_ready = False

    def set_leds(self, color):
        """Set all LEDs to a given RGB colour."""
        if not self.leds_ready:
            return
        try:
            self.chest_led.set(color)
            self.lfoot_led.set(color)
            self.rfoot_led.set(color)
            self.face_led_r.set(color)
            self.face_led_l.set(color)
            self.ear_led_r.set(color & 0xFF)
            self.ear_led_l.set(color & 0xFF)
        except Exception:
            pass

    def flash_leds(self, color1, color2, times=3):
        """Flash LEDs between two colours for visual effect."""
        for _ in range(times):
            self.set_leds(color1)
            self.wait(200)
            self.set_leds(color2)
            self.wait(200)

    # -----------------------------------------------------------------------
    # Motion control
    # -----------------------------------------------------------------------

    def play_motion(self, motion):
        """Start a motion, stopping any currently playing motion first."""
        if self.currently_playing and not self.currently_playing.isOver():
            self.currently_playing.stop()
        motion.play()
        self.currently_playing = motion

    def wait_for_motion(self, motion):
        """Block until the motion finishes, stepping simulation each tick."""
        while not motion.isOver():
            if self.step(self.time_step) == -1:
                sys.exit(0)

    def play_and_wait(self, motion, label=""):
        """Play a motion and wait for completion with optional logging."""
        if label:
            print(f"  >> Playing: {label}")
        self.play_motion(motion)
        self.wait_for_motion(motion)

    def wait(self, ms):
        """Wait for given milliseconds in simulation time."""
        start = self.getTime()
        while self.getTime() - start < ms / 1000.0:
            if self.step(self.time_step) == -1:
                sys.exit(0)

    # -----------------------------------------------------------------------
    # Dance movements
    # -----------------------------------------------------------------------

    def movement_1_taichi_opening(self):
        """
        Movement 1: Tai Chi Opening
        A slow flowing opening that sets the tone for the performance.
        Both arms sweep in wide arcs while legs shift weight gracefully.
        Limbs: Both arms, both legs, torso
        Duration: ~15 seconds
        Pre-built motion: TaiChi.motion
        """
        print("\n[MOVEMENT 1] Tai Chi Opening — Flowing multi-limb sequence")
        print("  Limbs: Both arms, both legs, torso rotation")
        self.set_leds(0x00FF80)  # mint green = natural garden opening

        self.play_and_wait(self.motion_taichi, "TaiChi.motion")

        print("  Movement 1 complete.")

    def movement_2_oscillating_turns(self):
        """
        Movement 2: Oscillating Turns
        The robot sways left and right three times using 40-degree turns,
        creating a rhythmic swaying dance effect unique to this routine.
        Limbs: Both legs (stepping), both arms (balance), full torso
        Duration: ~12 seconds (3 left-right cycles)
        Pre-built motions: TurnLeft40.motion + TurnRight40.motion (x3)
        """
        print("\n[MOVEMENT 2] Oscillating Turns — Rhythmic swaying rotation x3")
        print("  Limbs: Both legs, both arms, full torso")
        self.set_leds(0xFFAA00)  # amber = warm energetic sway

        for i in range(3):
            print(f"  Turn cycle {i+1}/3...")
            self.play_and_wait(self.motion_turn_left40,  "TurnLeft40.motion")
            self.play_and_wait(self.motion_turn_right40, "TurnRight40.motion")

        print("  Movement 2 complete.")

    def movement_3_double_kick(self):
        """
        Movement 3: Double Kick
        Two consecutive powerful kicks with the left leg while both
        arms swing outward for balance — a high-energy repeated action.
        Limbs: Left leg (kick), both arms (balance swing)
        Duration: ~8 seconds (2 kick repetitions)
        Pre-built motion: Shoot.motion (repeated x2)
        """
        print("\n[MOVEMENT 3] Double Kick — Two consecutive kicks")
        print("  Limbs: Left leg (kick), both arms (balance)")
        self.flash_leds(0xFF0000, 0xFF6600, times=3)  # red/orange flash = power kick
        self.set_leds(0xFF0000)

        for i in range(2):
            print(f"  Kick {i+1}/2...")
            self.play_and_wait(self.motion_shoot, "Shoot.motion")
            self.wait(300)  # brief recovery pause between kicks

        print("  Movement 3 complete.")

    def movement_4_side_shuffle(self):
        """
        Movement 4: Side Shuffle Combo
        Four alternating side steps (left-right x2) creating a lateral
        shuffle that engages both legs in weight transfer and stepping.
        Limbs: Both legs (stepping), both arms (counter-swing)
        Duration: ~12 seconds (2 left-right cycles)
        Pre-built motions: SideStepLeft.motion + SideStepRight.motion (x2)
        """
        print("\n[MOVEMENT 4] Side Shuffle Combo — Lateral shuffle x2")
        print("  Limbs: Both legs (stepping), both arms (counter-swing)")
        self.set_leds(0x8800FF)  # purple = smooth groove

        for i in range(2):
            print(f"  Shuffle cycle {i+1}/2...")
            self.play_and_wait(self.motion_step_left,  "SideStepLeft.motion")
            self.play_and_wait(self.motion_step_right, "SideStepRight.motion")

        print("  Movement 4 complete.")

    def movement_5_wave_and_march_finale(self):
        """
        Movement 5: Wave and March Finale
        A three-part closing gesture: wave goodbye, march forward two
        steps, then step back two steps as a farewell performance exit.
        Limbs: Right arm (wave), both legs + arms (march forward/back)
        Duration: ~10 seconds
        Pre-built motions: HandWave + Forwards50 x2 + Backwards x2
        """
        print("\n[MOVEMENT 5] Wave and March Finale — Grand closing!")
        print("  Limbs: Right arm (wave), both legs + arms (march)")
        self.flash_leds(0x00FF00, 0x0000FF, times=4)
        self.set_leds(0x00FF00)

        # Wave farewell
        self.play_and_wait(self.motion_handwave, "HandWave.motion")
        self.wait(200)

        # March forward two steps
        for i in range(2):
            self.play_and_wait(self.motion_forwards, "Forwards50.motion")

        # Step back two steps
        for i in range(2):
            self.play_and_wait(self.motion_backwards, "Backwards.motion")

        # Victory flash
        self.flash_leds(0xFFFFFF, 0x000000, times=5)
        self.set_leds(0x00FF80)

        print("  Movement 5 complete — Routine finished!")

    # -----------------------------------------------------------------------
    # Full dance routine
    # -----------------------------------------------------------------------

    def perform_routine(self):
        """Performs the complete 5-movement dance routine in sequence."""
        self.routine_count += 1
        print(f"\n{'='*55}")
        print(f"DANCE ROUTINE — Performance {self.routine_count}")
        print(f"Time: {self.getTime():.1f}s")
        print(f"{'='*55}")

        self.flash_leds(0x00FF80, 0xFF0000, times=3)
        self.wait(500)

        self.movement_1_taichi_opening()
        self.wait(400)

        self.movement_2_oscillating_turns()
        self.wait(400)

        self.movement_3_double_kick()
        self.wait(400)

        self.movement_4_side_shuffle()
        self.wait(400)

        self.movement_5_wave_and_march_finale()
        self.wait(1000)

        print(f"\n[ROUTINE {self.routine_count}] Complete at t={self.getTime():.1f}s")

    # -----------------------------------------------------------------------
    # Main loop
    # -----------------------------------------------------------------------

    def run(self):
        """Main loop — performs REPEAT_COUNT routines then holds."""
        if self.step(self.time_step) == -1:
            sys.exit(0)

        print(f"\n[INIT] NAO robot ready in outdoor garden.")
        print(f"[INIT] Will perform "
              f"{REPEAT_COUNT if REPEAT_COUNT > 0 else 'infinite'} routine(s).\n")

        self.wait(1000)

        count = 0
        while True:
            self.perform_routine()
            count += 1

            if REPEAT_COUNT > 0 and count >= REPEAT_COUNT:
                print(f"\n[DONE] All {REPEAT_COUNT} routines complete.")
                self.set_leds(0x00FF80)
                while True:
                    if self.step(self.time_step) == -1:
                        sys.exit(0)

            self.wait(2000)
            print("\n[REPEAT] Starting next routine...\n")


def main():
    robot = NaoDance3()
    robot.run()


if __name__ == '__main__':
    main()
