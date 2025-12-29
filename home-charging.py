import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QHBoxLayout, QVBoxLayout, QFrame, QSizePolicy
)
from PySide6.QtGui import QFont, QPixmap, QIcon
from PySide6.QtCore import Qt, QSize

class ModernAppUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Modern Mobile UI")
        self.setMinimumSize(600, 400)
        
        self.setStyleSheet("""
            QWidget#MainWin {
                background-color: #2D1B36; 
            }
        """)
        self.setObjectName("MainWin")

        self.init_ui()

    def init_ui(self):
        outer_layout = QHBoxLayout(self)
        outer_layout.setContentsMargins(40, 40, 40, 40)

        # ================= MAIN CARD PANEL =================
        card_panel = QFrame()
        card_panel.setObjectName("CardPanel")
        card_panel.setStyleSheet("""
            QFrame#CardPanel {
                background-color: #F8F7FA;
                border-radius: 20px;
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)
        
        card_layout = QHBoxLayout(card_panel)
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(0)
        outer_layout.addWidget(card_panel)

        # ================= LEFT SECTION (Battery) =================
        left_section = QWidget()
        left_layout = QVBoxLayout(left_section)
        left_layout.setAlignment(Qt.AlignCenter)
        left_layout.setSpacing(10) # Baseline spacing CHANGE

        charge_text = QLabel("56%")
        charge_text.setStyleSheet("font-size: 20px; font-weight: bold; color: #333;")
        
        battery_img = QLabel()
        battery_pix = QPixmap("./images/Battery.png")
        battery_img.setPixmap(battery_pix.scaled(80, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        
        plug_icon = QLabel("🔌")
        plug_icon.setStyleSheet("font-size: 15px; background-color: #B7E21D; border-radius: 5px; padding: 5px;")

        left_layout.addWidget(charge_text, 0, Qt.AlignCenter)
        left_layout.addWidget(battery_img, 0, Qt.AlignCenter) #CHANGE
        left_layout.addWidget(plug_icon, 0, Qt.AlignCenter)

        # ================= MIDDLE SECTION (Logo & Buttons) =================
        mid_section = QWidget()
        mid_layout = QVBoxLayout(mid_section)
        mid_layout.setSpacing(30) # Standardized to match Left CHANGE
        mid_layout.setAlignment(Qt.AlignCenter) # Standardized to match Left

        logo = QLabel()
        logo_pix = QPixmap("./images/logo.png")
        logo.setPixmap(logo_pix.scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation))


        gen_btn = QPushButton("Generate Report")
        # Height fixed, width responsive
        gen_btn.setFixedHeight(50)

        gen_btn.setStyleSheet("""
        QPushButton {
            background-color: #C8F000;                  /* Bright green */
            color: #000000;
            border-radius: 14px;
            font-weight: bold;
            font-size: 15px;
            padding: 10px 24px;

            /* Fake shadow / depth */
            border-bottom: 4px solid #9EBE00;
        }

        QPushButton:hover {
            background-color: #B7E21D;
        }

        QPushButton:pressed {
            background-color: #B7E21D;
            border-bottom: 1px solid #9EBE00;
            padding-top: 12px;   /* pressed effect */
        }
        """)

        gen_btn.clicked.connect(generateReport)





        up_btn = QPushButton("Upload to Server")
        up_btn.setFixedHeight(50) # Height kept, width is now responsive
        up_btn.setStyleSheet("""
            QPushButton {
                background-color: white;
                color: black;
                border-radius: 12px;
                font-weight: bold;  
                border: 1px solid black;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #F0F0F0; }
        """)
        up_btn.clicked.connect(upload2server)
        # up_btn.clicked.connect(lambda: print("Generate report in the terminal"))

        

        mid_layout.addWidget(logo, 0, Qt.AlignCenter)
        mid_layout.addWidget(gen_btn)
        mid_layout.addWidget(up_btn)

        # ================= RIGHT SECTION (Status Icons) =================
        # Changed from QFrame to QWidget to match Left Section behavior
        
        right_section = QWidget() 
        right_layout = QVBoxLayout(right_section)
        right_layout.setAlignment(Qt.AlignCenter) 
        right_layout.setSpacing(15) 

        def create_clickable_icon(path, name):
            # Using QPushButton instead of QLabel to make it natively clickable
            btn = QPushButton()
            btn.setIcon(QIcon(path))
            btn.setIconSize(QSize(50, 50)) # FIX: Use QSize directly
            btn.setFixedSize(60, 60)
            
            # Styling to remove the default button box and keep it clean
            btn.setStyleSheet("""
                QPushButton {
                    border: none;
                    background-color: transparent;
                    padding: 5px;
                }
                QPushButton:hover {
                    background-color: rgba(0, 0, 0, 0.05);
                    border-radius: 10px;
                }
                QPushButton:pressed {
                    background-color: rgba(0, 0, 0, 0.1);
                }
            """)
            
            # Connect to a lambda that prints which icon was clicked
            btn.clicked.connect(lambda: print(f"{name} icon clicked"))
            return btn

        def create_h_line():
            line = QFrame()
            line.setFrameShape(QFrame.HLine)
            line.setStyleSheet("color: #191825; font-weight: bold;")
            line.setFixedWidth(80) # Adjust width to fit the section
            return line

        # Icons added as clickable buttons
        right_layout.addWidget(create_clickable_icon("./images/user.png", "User"))
        right_layout.addWidget(create_h_line())
        right_layout.addWidget(create_clickable_icon("./images/wifi.png", "WiFi"))
        right_layout.addWidget(create_h_line())
        right_layout.addWidget(create_clickable_icon("./images/sync.png", "Sync"))

        # ================= ASSEMBLE =================
        v_line1 = QFrame()
        v_line1.setFrameShape(QFrame.VLine)
        v_line1.setStyleSheet("color: #191825; font-weight: bold;")
        
        v_line2 = QFrame() # Added second visual divider for consistency
        v_line2.setFrameShape(QFrame.VLine)
        v_line2.setStyleSheet("color: #191825; font-weight: bold;")

        # All sections now use stretch factor 1 for exact equal responsiveness
        card_layout.addWidget(left_section, 1)
        card_layout.addWidget(v_line1)
        card_layout.addWidget(mid_section, 1)
        card_layout.addWidget(v_line2)
        card_layout.addWidget(right_section, 1)




def generateReport(self):
    print("Generate report")

def upload2server(self):
    print("Report uploaded to server")



if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    window = ModernAppUI()
    window.show()
    sys.exit(app.exec())