# import sys
# from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel
# from PySide6.QtGui import QPainter, QPen, QColor
# from PySide6.QtCore import Qt, QPoint

# class VerticalProgressList(QWidget):
#     def __init__(self, steps, current_index):
#         super().__init__()
#         self.steps = steps
#         self.current_index = current_index
#         self.setMinimumWidth(280)
        
#         # Create the text labels
#         self.main_layout = QVBoxLayout(self)
#         self.main_layout.setContentsMargins(60, 0, 0, 0)
#         self.main_layout.setSpacing(35)
#         self.main_layout.setAlignment(Qt.AlignVCenter)

#         for i, text in enumerate(self.steps):
#             lbl = QLabel(text)
#             if i <= self.current_index:
#                 lbl.setStyleSheet("color: #1A1A1B; font-size: 18px; font-weight: bold;")
#             else:
#                 lbl.setStyleSheet("color: #8E8E93; font-size: 16px; font-weight: normal;")
#             self.main_layout.addWidget(lbl)

#     def paintEvent(self, event):
#         painter = QPainter(self)
#         painter.setRenderHint(QPainter.Antialiasing)
        
#         lime_green = QColor("#C8F000")
#         gray_line = QColor("#D1D1D6")
#         dark_bullet = QColor("#2D1B36")

#         x_center = 35 
#         y_start = 45  # Align with the first label center

#         for i in range(len(self.steps)):
#             y_pos = y_start + (i * 61) # Row spacing

#             # Draw line to next step
#             if i < len(self.steps) - 1:
#                 pen_color = lime_green if i < self.current_index else gray_line
#                 painter.setPen(QPen(pen_color, 3))
#                 painter.drawLine(x_center, y_pos + 12, x_center, y_pos + 48)

#             # Draw Icon
#             if i < self.current_index:
#                 painter.setBrush(lime_green)
#                 painter.setPen(Qt.NoPen)
#                 painter.drawEllipse(QPoint(x_center, y_pos), 12, 12)
#                 painter.setPen(QPen(Qt.black, 2))
#                 painter.drawLine(x_center-4, y_pos, x_center-1, y_pos+3)
#                 painter.drawLine(x_center-1, y_pos+3, x_center+5, y_pos-4)
#             elif i == self.current_index:
#                 painter.setBrush(dark_bullet)
#                 painter.setPen(Qt.NoPen)
#                 painter.drawEllipse(QPoint(x_center, y_pos), 8, 8)
#             else:
#                 painter.setBrush(gray_line)
#                 painter.setPen(Qt.NoPen)
#                 painter.drawEllipse(QPoint(x_center, y_pos), 5, 5)



import sys
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout
from PySide6.QtGui import QPainter, QPen, QColor
from PySide6.QtCore import Qt, QPoint

class VerticalProgressList(QWidget):
    def __init__(self, steps, current_index):
        super().__init__()
        self.steps = steps
        self.current_index = current_index
        self.setMinimumWidth(250)
        
        # Use a layout that stretches rows equally
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        self.row_widgets = [] # Store references to calculate positions

        for i, text in enumerate(self.steps):
            row_container = QWidget()
            row_layout = QHBoxLayout(row_container)
            row_layout.setContentsMargins(70, 0, 0, 0) 

            lbl = QLabel(text)
            if i <= self.current_index:
                lbl.setStyleSheet("color: #1A1A1B; font-size: 16px; font-weight: bold;")
            else:
                lbl.setStyleSheet("color: #8E8E93; font-size: 14px; font-weight: 500;")
            
            row_layout.addWidget(lbl)
            self.main_layout.addWidget(row_container, 1) # Added stretch factor '1'
            self.row_widgets.append(row_container)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        lime_green = QColor("#C8F000")
        gray_line = QColor("#D1D1D6")
        dark_bullet = QColor("#2D1B36")
        x_center = 40 

        # Calculate dynamic centers of each row for perfect responsiveness
        centers = []
        for widget in self.row_widgets:
            # Finding the vertical center of the container relative to 'self'
            y_mid = widget.geometry().center().y()
            centers.append(y_mid)

        for i in range(len(self.steps)):
            y_pos = centers[i]

            # 1. Draw Connecting Lines (Dynamic length based on row height)
            if i < len(self.steps) - 1:
                next_y_pos = centers[i+1]
                pen_color = lime_green if i < self.current_index else gray_line
                painter.setPen(QPen(pen_color, 2))
                # Line spans exactly between the icons regardless of window stretch
                painter.drawLine(x_center, y_pos + 12, x_center, next_y_pos - 12)

            # 2. Draw Icons (Stays centered with text)
            if i < self.current_index:
                painter.setBrush(lime_green)
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(QPoint(x_center, y_pos), 10, 10)
                painter.setPen(QPen(Qt.black, 2))
                painter.drawLine(x_center-4, y_pos, x_center-1, y_pos+3)
                painter.drawLine(x_center-1, y_pos+3, x_center+4, y_pos-3)
            elif i == self.current_index:
                painter.setBrush(dark_bullet)
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(QPoint(x_center, y_pos), 8, 8)
            else:
                painter.setBrush(gray_line)
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(QPoint(x_center, y_pos), 4, 4)