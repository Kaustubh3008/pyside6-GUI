import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QHBoxLayout, QVBoxLayout, QFrame, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt, QSize, QTimer 
from step4 import ModernLandscapeUI4
from PySide6.QtGui import QFont, QPixmap, QIcon, QColor, QTransform
from PySide6.QtCore import Qt, QSize
from step31 import VerticalProgressList

class ModernLandscapeUI3(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Responsive Landscape Interface")
        
        # CHANGED: Use minimum size instead of fixed size for responsiveness
        self.setMinimumSize(600, 350)
        self.resize(600, 350)
        
        # Main background styling
        self.setStyleSheet("QWidget#PhoneBody { background-color: #F0F0F5; border-radius: 20px; }")
        self.setObjectName("PhoneBody")

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 10, 20, 20)
        main_layout.setSpacing(0)

        # ================= STATUS BAR =================
        status_bar = QFrame()
        status_bar.setFixedHeight(45) 
        status_bar.setStyleSheet("background-color: white; border-top-left-radius: 15px; border-top-right-radius: 15px;")
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(20, 0, 20, 0)


        # --- NEW: LAYERED BATTERY UI (Matches Image) ---
        battery_container = QWidget()
        battery_container.setFixedSize(60, 25) # Size to match status bar height
        
        # 1. The Battery Image (Background)
        battery_bg = QLabel(battery_container)
        battery_pix = QPixmap("./images/Battery.png") 
        if not battery_pix.isNull():
            transform = QTransform().rotate(90)
            rotated_pix = battery_pix.transformed(transform, Qt.SmoothTransformation)
            battery_bg.setPixmap(rotated_pix.scaled(60, 25, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        battery_bg.setGeometry(0, 0, 60, 25)

        # 2. The Percentage Text (Overlay)
        battery_text = QLabel("56%", battery_container)
        battery_text.setGeometry(0, 0, 60, 25) # Fill the container
        battery_text.setAlignment(Qt.AlignCenter)
        battery_text.setStyleSheet("""
            color: #1A1A1B; 
            font-size: 10px; 
            font-weight: 900; 
            background: transparent;
            padding-right: 4px; /* Move slightly left to center in battery body */
        """)

        # Right: Icons
        icon_container = QWidget()
        icon_layout = QHBoxLayout(icon_container)
        icon_layout.setSpacing(15)
        
        # CHANGED: Helper function now creates a transparent QPushButton
        def create_clickable_status_icon(path, name):
            btn = QPushButton()
            pix = QPixmap(path)
            if not pix.isNull():
                btn.setIcon(QIcon(pix))
                btn.setIconSize(QSize(20, 20))
            
            # Keep it looking like a label (transparent) but with hover effects
            btn.setFixedSize(30, 30)
            btn.setStyleSheet("""
                QPushButton {
                    border: none;
                    background-color: transparent;
                }
                QPushButton:hover {
                    background-color: rgba(0, 0, 0, 0.05);
                    border-radius: 5px;
                }
                QPushButton:pressed {
                    background-color: rgba(0, 0, 0, 0.1);
                }
            """)
            
            # Connect click event
            btn.clicked.connect(lambda: print(f"{name} status icon clicked"))
            return btn

        # Added icons as clickable buttons
        icon_layout.addWidget(create_clickable_status_icon("./images/sync.svg", "Sync"))
        icon_layout.addWidget(create_clickable_status_icon("./images/wifi.svg", "WiFi"))
        icon_layout.addWidget(create_clickable_status_icon("./images/user.png", "User"))


        status_layout.addWidget(battery_container)
        status_layout.addStretch()
        status_layout.addWidget(icon_container)
        
        main_layout.addWidget(status_bar)

        # ================= MAIN CONTENT CARD =================
        content_card = QFrame()
        content_card.setObjectName("MainCard")
        content_card.setStyleSheet("""
            QFrame#MainCard {
                background-color: white;
                border-bottom-left-radius: 15px;
                border-bottom-right-radius: 15px;
            }
        """)
        
        card_shadow = QGraphicsDropShadowEffect()
        card_shadow.setBlurRadius(25)
        card_shadow.setYOffset(8)
        card_shadow.setColor(QColor(0, 0, 0, 30))
        content_card.setGraphicsEffect(card_shadow)

        card_layout = QHBoxLayout(content_card)
        card_layout.setContentsMargins(40, 20, 40, 20)
        card_layout.setSpacing(0)


        # --- LEFT COLUMN (Bulleted List) ---
        steps = ["Insert Sample", "Spreading Grains", "Taking Images", "Show Result"]
        left_col = VerticalProgressList(steps, current_index=1)


        # --- VERTICAL DIVIDER ---
        divider = QFrame()
        divider.setFrameShape(QFrame.VLine)
        divider.setStyleSheet("background-color: #191825;")
        # CHANGED: Remove fixed width to allow container scaling
        divider.setFixedWidth(1)

        
        # RIGHT COLUMN
        right_side = QWidget()
        right_layout = QVBoxLayout(right_side)
        right_layout.setAlignment(Qt.AlignCenter)
        right_layout.setSpacing(5)

        title = QLabel("Spreading Your Grains")
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #1A1A1B;")
        
        # Container for the background curved lines and the grain
        vibe_container = QWidget()
        vibe_container.setFixedSize(200, 200) # Adjust size to fit your background image
        
        # 1. Background Image (The curved lines)
        bg_vibe = QLabel(vibe_container)
        vibe_pix = QPixmap("./images/curve.png") # Your background curves image
        if not vibe_pix.isNull():
            bg_vibe.setPixmap(vibe_pix.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        bg_vibe.setGeometry(0, 0, 200, 200)
        bg_vibe.setAlignment(Qt.AlignCenter)

        # 2. Foreground Image (The grain kernel)
        grain_img = QLabel(vibe_container)
        grain_pix = QPixmap("./images/grain.png")
        if not grain_pix.isNull():
            # Scaled slightly smaller than container to stay inside curves
            grain_img.setPixmap(grain_pix.scaled(100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        
        # Center the grain exactly inside the container
        grain_img.setGeometry(50, 50, 100, 100) 
        grain_img.setAlignment(Qt.AlignCenter)
        grain_img.setStyleSheet("background: transparent;")

        right_layout.addStretch()
        right_layout.addWidget(title, 0, Qt.AlignCenter)
        right_layout.addWidget(vibe_container, 0, Qt.AlignCenter) # Added the container here
        right_layout.addStretch()

        # CHANGED: Apply stretch factors (1:0:1) so columns share space equally
        card_layout.addWidget(left_col, 1)
        card_layout.addWidget(divider)
        card_layout.addWidget(right_side, 1)

        # CHANGED: Added stretch to the main content card so it fills available space
        main_layout.addWidget(content_card, 1)


        QTimer.singleShot(5000, self.auto_navigate_to_step4)
    
    def auto_navigate_to_step4(self):
        print("5 seconds elapsed. Moving to Step 4...")
        # Create a strong reference to the next window
        self.step4_window = ModernLandscapeUI4()
        self.step4_window.show()
        self.close()

    


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = ModernLandscapeUI3()
    window.show()
    sys.exit(app.exec())