import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QHBoxLayout, QVBoxLayout, QFrame, QGraphicsDropShadowEffect
)
from PySide6.QtGui import QFont, QPixmap, QIcon, QColor, QTransform
from PySide6.QtCore import Qt, QSize
from step3 import ModernLandscapeUI3

class ModernLandscapeUI(QWidget):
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
        
        def create_status_icon(path):
            lbl = QLabel()
            pix = QPixmap(path)
            if not pix.isNull():
                lbl.setPixmap(pix.scaled(20, 20, Qt.KeepAspectRatio, Qt.SmoothTransformation))
            return lbl

        icon_layout.addWidget(create_status_icon("./images/sync.svg"))
        icon_layout.addWidget(create_status_icon("./images/wifi.svg"))
        icon_layout.addWidget(create_status_icon("./images/user.png"))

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
        left_col = QWidget()
        list_layout = QVBoxLayout(left_col)
        list_layout.setAlignment(Qt.AlignVCenter)
        list_layout.setSpacing(18)

        items = ["Insert Sample", "Spreading Grains", "Taking Images", "Show Result"]

        for i, item in enumerate(items):
            row = QWidget()
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(10) # Space between bullet container and text

            # --- FIXED BULLET ALIGNMENT LOGIC ---
            # We create a container for the bullet to ensure the centers always align
            bullet_container = QWidget()
            bullet_container.setFixedWidth(30) # Fixed width ensures vertical alignment
            bullet_inner_layout = QHBoxLayout(bullet_container)
            bullet_inner_layout.setContentsMargins(0, 0, 0, 0)
            bullet_inner_layout.setAlignment(Qt.AlignCenter)

            bullet = QLabel("●")
            text = QLabel(item)

            if i == 0:
                # Large bullet for active step
                bullet.setStyleSheet("color: #2D1B36; font-size: 24px;")
                text.setStyleSheet("color: #1A1A1B; font-size: 18px; font-weight: bold;")
            else:
                # Smaller bullets for other steps
                bullet.setStyleSheet("color: #8E8E93; font-size: 12px;")
                text.setStyleSheet("color: #4A4A4A; font-size: 14px; font-weight: 500;")

            bullet_inner_layout.addWidget(bullet)
            
            row_layout.addWidget(bullet_container)
            row_layout.addWidget(text)
            row_layout.addStretch()
            list_layout.addWidget(row)

        # --- VERTICAL DIVIDER ---
        divider = QFrame()
        divider.setFrameShape(QFrame.VLine)
        divider.setStyleSheet("background-color: #191825;")
        divider.setFixedWidth(1)

        # --- RIGHT COLUMN ---
        right_col = QWidget()
        action_layout = QVBoxLayout(right_col)
        action_layout.setAlignment(Qt.AlignCenter)
        action_layout.setSpacing(15)

        header_text = QLabel("Insert 100g Sample")
        header_text.setStyleSheet("color: #1A1A1B; font-size: 22px; font-weight: bold;")
        header_text.setAlignment(Qt.AlignCenter)

        start_btn = QPushButton("Start")
        start_btn.setMinimumSize(140, 50)
        start_btn.setMaximumSize(220, 60)
        
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #C8F000; color: black;
                border-radius: 10px; font-weight: 900; font-size: 18px;
            }
            QPushButton:hover { background-color: #B7E21D; }
        """)

        start_btn.clicked.connect(self.startClicked)
        
        btn_shadow = QGraphicsDropShadowEffect()
        btn_shadow.setBlurRadius(10)
        btn_shadow.setYOffset(3)
        btn_shadow.setColor(QColor(0, 0, 0, 50))
        start_btn.setGraphicsEffect(btn_shadow)

        action_layout.addStretch()
        action_layout.addWidget(header_text)
        action_layout.addWidget(start_btn)
        action_layout.addStretch()

        # CHANGED: Apply stretch factors (1:0:1) so columns share space equally
        card_layout.addWidget(left_col, 1)
        card_layout.addWidget(divider)
        card_layout.addWidget(right_col, 1)

        # CHANGED: Added stretch to the main content card so it fills available space
        main_layout.addWidget(content_card, 1)


    # --- CHANGE: Logic to switch windows ---
    def startClicked(self):
            print("Step 1 -> Navigating to Step 3")
            # Creating a strong reference to the new window
            self.step3_window = ModernLandscapeUI3() 
            self.step3_window.show()
            self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    window = ModernLandscapeUI()
    window.show()
    sys.exit(app.exec())