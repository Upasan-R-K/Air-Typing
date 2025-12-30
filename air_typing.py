"""
Air Typing - Hand Gesture Virtual Keyboard
==========================================

A professional air typing application using MediaPipe for accurate hand tracking.
Type in the air and control your computer with intuitive hand gestures.

Features:
- Real-time hand tracking with MediaPipe
- Virtual keyboard with pinch gesture typing
- Mouse control mode with cursor movement
- Visual feedback and professional UI
- Types into any application

Author: Upasan R K
Repository: https://github.com/Upasan-R-K/Air-Typing
License: MIT
"""

import cv2
import mediapipe as mp
import pyautogui
import numpy as np
from collections import deque
import time

class AirTyping:
    """
    Air Typing Application - Hand Gesture Virtual Keyboard
    
    A professional application for typing in the air using hand gestures.
    Uses MediaPipe for accurate hand tracking and OpenCV for UI rendering.
    """
    
    VERSION = "1.0.0"
    
    def __init__(self):
        # Initialize MediaPipe Hands
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.mp_draw = mp.solutions.drawing_utils
        
        # Keyboard layout - cleaner design
        self.keys = [
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M'],
            ['SPACE', 'BKSP', 'ENTER']
        ]
        
        self.key_positions = []
        self.typed_text = ""
        
        # Mouse control
        self.screen_w, self.screen_h = pyautogui.size()
        self.smoothing = 5
        self.prev_positions = deque(maxlen=self.smoothing)
        
        # Mode: 'keyboard' or 'mouse'
        self.mode = 'keyboard'
        
        # Gesture detection
        self.last_action_time = 0
        self.action_cooldown = 0.5
        self.pinch_threshold = 40
        self.last_key = None
        
    def calculate_distance(self, p1, p2):
        """Calculate Euclidean distance between two points"""
        return np.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    
    def draw_keyboard(self, frame):
        """Draw virtual keyboard on frame with better aesthetics"""
        h, w, _ = frame.shape
        key_w, key_h = 70, 70
        margin = 12
        start_y = h - 340
        
        self.key_positions = []
        
        # Draw semi-transparent background for keyboard area
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, start_y - 20), (w, h), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.3, frame, 0.7, 0, frame)
        
        for row_idx, row in enumerate(self.keys):
            row_len = len(row)
            # Calculate total width needed for this row
            total_width = row_len * key_w + (row_len - 1) * margin
            
            # Special handling for bottom row
            if row_idx == 3:  # SPACE, BKSP, ENTER row
                total_width = key_w * 3 + key_w * 2 + margin * 2  # SPACE is 3x width
            
            start_x = (w - total_width) // 2
            
            for col_idx, key in enumerate(row):
                x = start_x + col_idx * (key_w + margin)
                y = start_y + row_idx * (key_h + margin)
                
                # Special width for certain keys
                if key == 'SPACE':
                    current_key_w = key_w * 3
                elif key in ['BKSP', 'ENTER']:
                    current_key_w = key_w
                else:
                    current_key_w = key_w
                
                # Adjust x position for bottom row keys
                if row_idx == 3:
                    if key == 'BKSP':
                        x = start_x + key_w * 3 + margin
                    elif key == 'ENTER':
                        x = start_x + key_w * 3 + key_w + margin * 2
                
                # Draw key with gradient effect
                # Background
                cv2.rectangle(frame, (x, y), (x + current_key_w, y + key_h), 
                            (40, 40, 40), -1)
                # Border
                cv2.rectangle(frame, (x, y), (x + current_key_w, y + key_h), 
                            (100, 200, 255), 3)
                # Inner highlight
                cv2.rectangle(frame, (x + 2, y + 2), (x + current_key_w - 2, y + key_h - 2), 
                            (60, 60, 60), 1)
                
                # Draw key text
                if key == 'SPACE':
                    display_text = 'SPACE'
                elif key == 'BKSP':
                    display_text = 'BACK'
                elif key == 'ENTER':
                    display_text = 'ENTER'
                else:
                    display_text = key
                
                font_scale = 0.4 if key in ['SPACE', 'BKSP', 'ENTER'] else 0.8
                thickness = 2
                text_size = cv2.getTextSize(display_text, cv2.FONT_HERSHEY_SIMPLEX, 
                                           font_scale, thickness)[0]
                text_x = x + (current_key_w - text_size[0]) // 2
                text_y = y + (key_h + text_size[1]) // 2
                
                cv2.putText(frame, display_text, (text_x, text_y), 
                          cv2.FONT_HERSHEY_SIMPLEX, font_scale, 
                          (255, 255, 255), thickness)
                
                # Store key position
                self.key_positions.append({
                    'key': key,
                    'x': x,
                    'y': y,
                    'w': current_key_w,
                    'h': key_h
                })
    
    def check_key_press(self, finger_pos):
        """Check if finger is over a key"""
        for key_info in self.key_positions:
            if (key_info['x'] < finger_pos[0] < key_info['x'] + key_info['w'] and
                key_info['y'] < finger_pos[1] < key_info['y'] + key_info['h']):
                return key_info['key']
        return None
    
    def smooth_position(self, x, y):
        """Smooth position for stable cursor movement"""
        self.prev_positions.append((x, y))
        avg_x = sum(p[0] for p in self.prev_positions) / len(self.prev_positions)
        avg_y = sum(p[1] for p in self.prev_positions) / len(self.prev_positions)
        return int(avg_x), int(avg_y)
    
    def run(self):
        """Main application loop"""
        cap = cv2.VideoCapture(0)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        print("=" * 70)
        print(f"Air Typing v{self.VERSION} - Hand Gesture Virtual Keyboard")
        print("=" * 70)
        print("🎯 READY TO TYPE IN THE AIR!")
        print("")
        print("INSTRUCTIONS:")
        print("  • Show your hand to the camera")
        print("  • Pinch index finger and thumb together to type/click")
        print("  • In keyboard mode: pinch over keys to type")
        print("  • In mouse mode: move index finger to control cursor")
        print("")
        print("CONTROLS:")
        print("  M - Switch between keyboard and mouse mode")
        print("  C - Clear typed text")
        print("  Q - Quit application")
        print("=" * 70)
        print("")
        print("Starting camera... Please wait...")
        print("")
        
        # Disable PyAutoGUI failsafe for better UX
        pyautogui.FAILSAFE = False
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            h, w, _ = frame.shape
            
            # Convert to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.hands.process(rgb_frame)
            
            # Draw clean header bar
            header_height = 100
            overlay = frame.copy()
            cv2.rectangle(overlay, (0, 0), (w, header_height), (0, 0, 0), -1)
            cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
            
            # Draw mode indicator with simple text
            mode_color = (0, 255, 100) if self.mode == 'keyboard' else (255, 150, 0)
            mode_text = "KEYBOARD" if self.mode == 'keyboard' else "MOUSE"
            cv2.putText(frame, f"Mode: {mode_text}", (20, 50),
                       cv2.FONT_HERSHEY_SIMPLEX, 1.2, mode_color, 3)
            
            # Draw keyboard in keyboard mode
            if self.mode == 'keyboard':
                self.draw_keyboard(frame)
                # Display typed text in a nice box
                text_display = self.typed_text[-40:] if len(self.typed_text) > 40 else self.typed_text
                if not text_display:
                    text_display = "Start typing..."
                
                # Text display box
                text_box_y = header_height - 35
                cv2.rectangle(frame, (20, text_box_y - 5), (w - 20, text_box_y + 30), 
                            (40, 40, 40), -1)
                cv2.rectangle(frame, (20, text_box_y - 5), (w - 20, text_box_y + 30), 
                            (100, 200, 255), 2)
                cv2.putText(frame, text_display, (30, text_box_y + 20),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            else:
                # Mouse mode instructions
                cv2.putText(frame, "Move finger to control cursor | Pinch to click", 
                           (20, header_height - 20),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            
            current_time = time.time()
            
            # Process hand landmarks
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw hand landmarks
                    self.mp_draw.draw_landmarks(
                        frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                    
                    # Get index finger tip (landmark 8) and thumb tip (landmark 4)
                    index_tip = hand_landmarks.landmark[8]
                    thumb_tip = hand_landmarks.landmark[4]
                    
                    # Convert to pixel coordinates
                    index_x, index_y = int(index_tip.x * w), int(index_tip.y * h)
                    thumb_x, thumb_y = int(thumb_tip.x * w), int(thumb_tip.y * h)
                    
                    # Draw finger tips
                    cv2.circle(frame, (index_x, index_y), 12, (0, 255, 0), -1)
                    cv2.circle(frame, (thumb_x, thumb_y), 12, (255, 0, 0), -1)
                    cv2.line(frame, (index_x, index_y), (thumb_x, thumb_y), 
                            (255, 255, 0), 2)
                    
                    # Calculate pinch distance
                    pinch_distance = self.calculate_distance(
                        (index_x, index_y), (thumb_x, thumb_y))
                    
                    # Check for pinch gesture
                    is_pinching = pinch_distance < self.pinch_threshold
                    
                    # Visual pinch indicator - cleaner design
                    if is_pinching:
                        # Draw pinch indicator circle
                        mid_x = (index_x + thumb_x) // 2
                        mid_y = (index_y + thumb_y) // 2
                        cv2.circle(frame, (mid_x, mid_y), 25, (0, 255, 0), 3)
                        cv2.putText(frame, "PINCH", (mid_x - 35, mid_y - 35),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
                    # Pinch strength indicator - cleaner bar
                    pinch_strength = max(0, min(100, int((self.pinch_threshold - pinch_distance) / self.pinch_threshold * 100)))
                    if pinch_strength > 0:
                        # Background bar
                        cv2.rectangle(frame, (w - 250, 15), (w - 30, 35), (40, 40, 40), -1)
                        cv2.rectangle(frame, (w - 250, 15), (w - 30, 35), (100, 100, 100), 2)
                        
                        # Strength bar
                        bar_width = int(220 * pinch_strength / 100)
                        color = (0, 255, 0) if pinch_strength > 70 else (0, 255, 255)
                        cv2.rectangle(frame, (w - 250, 15), (w - 250 + bar_width, 35), color, -1)
                        
                        # Percentage text
                        cv2.putText(frame, f"{pinch_strength}%", (w - 280, 30),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                    
                    if self.mode == 'keyboard':
                        # Keyboard mode - type when pinching
                        if is_pinching:
                            pressed_key = self.check_key_press((index_x, index_y))
                            
                            if pressed_key and pressed_key != self.last_key:
                                if current_time - self.last_action_time > self.action_cooldown:
                                    # Handle key press and type into active application
                                    if pressed_key == 'BKSP':
                                        self.typed_text = self.typed_text[:-1]
                                        pyautogui.press('backspace')
                                    elif pressed_key == 'SPACE':
                                        self.typed_text += ' '
                                        pyautogui.press('space')
                                    elif pressed_key == 'ENTER':
                                        self.typed_text += '\n'
                                        pyautogui.press('enter')
                                    else:
                                        self.typed_text += pressed_key
                                        pyautogui.write(pressed_key.lower())
                                    
                                    self.last_key = pressed_key
                                    self.last_action_time = current_time
                                    
                                    # Highlight pressed key with animation
                                    for key_info in self.key_positions:
                                        if key_info['key'] == pressed_key:
                                            cv2.rectangle(frame, 
                                                        (key_info['x'], key_info['y']),
                                                        (key_info['x'] + key_info['w'], 
                                                         key_info['y'] + key_info['h']),
                                                        (0, 255, 0), -1)
                        else:
                            self.last_key = None
                    
                    elif self.mode == 'mouse':
                        # Mouse mode - control cursor with index finger
                        smooth_x, smooth_y = self.smooth_position(index_x, index_y)
                        
                        # Map to screen coordinates
                        screen_x = np.interp(smooth_x, [0, w], [0, self.screen_w])
                        screen_y = np.interp(smooth_y, [0, h], [0, self.screen_h])
                        
                        pyautogui.moveTo(screen_x, screen_y)
                        
                        # Click when pinching
                        if is_pinching:
                            if current_time - self.last_action_time > self.action_cooldown:
                                pyautogui.click()
                                self.last_action_time = current_time
                                cv2.putText(frame, "CLICK!", (w//2 - 50, h//2),
                                           cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            
            else:
                # No hand detected - show helpful message
                msg_y = h // 2 - 50
                cv2.putText(frame, "Show your hand to the camera", (w//2 - 250, msg_y),
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 200, 255), 2)
                cv2.putText(frame, "Pinch index + thumb to type", (w//2 - 220, msg_y + 50),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 2)
            
            # Draw controls help in bottom right - cleaner design
            help_bg_x, help_bg_y = w - 200, h - 160
            help_bg_w, help_bg_h = 180, 140
            
            # Semi-transparent background for help
            overlay = frame.copy()
            cv2.rectangle(overlay, (help_bg_x, help_bg_y), (help_bg_x + help_bg_w, help_bg_y + help_bg_h), (0, 0, 0), -1)
            cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
            cv2.rectangle(frame, (help_bg_x, help_bg_y), (help_bg_x + help_bg_w, help_bg_y + help_bg_h), (100, 100, 100), 1)
            
            help_text = [
                "CONTROLS:",
                "M - Mouse mode",
                "C - Clear text", 
                "Q - Quit app"
            ]
            
            for i, text in enumerate(help_text):
                color = (255, 255, 255) if i == 0 else (200, 200, 200)
                weight = 2 if i == 0 else 1
                cv2.putText(frame, text, (help_bg_x + 10, help_bg_y + 25 + i * 25),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, weight)
            
            # Display frame
            cv2.imshow('Air Typing - MediaPipe', frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('c'):
                self.typed_text = ""
            elif key == ord('m'):
                self.mode = 'mouse' if self.mode == 'keyboard' else 'keyboard'
                self.prev_positions.clear()
        
        cap.release()
        cv2.destroyAllWindows()
        print("\n" + "=" * 70)
        print("✨ Air Typing session ended. Thank you for using Air Typing!")
        print("=" * 70)

def main():
    """Main entry point for the Air Typing application."""
    try:
        app = AirTyping()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your camera connection and try again.")
    finally:
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
