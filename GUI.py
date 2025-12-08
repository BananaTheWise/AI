import sys
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QStackedWidget, QGridLayout, QLineEdit,
    QScrollArea, QTableWidget, QTableWidgetItem, QHeaderView
)
from dls import dls  # Import the refactored dls function

# --- App Stylesheet ---
STYLESHEET = """
    QMainWindow, QWidget {
        background-color: #212121;
        color: white;
    }

    #ContinueButton {
        background-color: #3c3c3c;
        color: %(color)s;
        font-size: 32px;
        font-weight: bold;
        border: 2px solid %(color)s;
        padding: 30px;
        border-radius: 5px;
    }
    #ContinueButton:hover {
        background-color: #4f4f4f;
    }

    #ColorButton {
        background-color: #2a2a2a;
        border: 2px solid #444;
        border-radius: 5px;
        font-size: 20px;
        padding: 30px;
    }
    #ColorButton:hover {
        background-color: #3a3a3a;
    }

    #themed-label {
        font-size: 32px;
        color: %(color)s;
        font-weight: bold;
        padding: 20px;
    }

    #themed-label-small {
        font-size: 18px;
        color: %(color)s;
        font-weight: bold;
    }

    #BackButton {
        background-color: #3c3c3c;
        color: %(color)s;
        font-size: 16px;
        border: none;
        padding: 12px 24px;
        border-radius: 3px;
    }
    #BackButton:hover {
        background-color: #4f4f4f;
    }

    #RunButton {
        background-color: #3c3c3c;
        color: %(color)s;
        font-size: 20px;
        font-weight: bold;
        border: 2px solid %(color)s;
        padding: 15px 40px;
        border-radius: 5px;
    }
    #RunButton:hover {
        background-color: #4f4f4f;
    }

    #themed-input {
        background-color: #333;
        color: white;
        border: 1px solid #555;
        border-radius: 3px;
        padding: 10px;
        font-size: 14px;
    }
    #themed-input:focus {
        border: 2px solid %(color)s;
    }

    #table-control-button {
        background-color: #555;
        color: %(color)s;
        padding: 10px 20px;
        border: none;
        border-radius: 3px;
        font-size: 14px;
    }
    #table-control-button:hover {
        background-color: #666;
    }

    #error-label {
        color: #E53935;
        font-size: 16px;
        font-weight: bold;
        padding: 10px;
    }

    #status-box {
        background-color: #2a2a2a;
        border: 2px solid %(color)s;
        border-radius: 5px;
        padding: 20px;
    }

    #result-label {
        font-size: 24px;
        font-weight: bold;
        color: %(color)s;
    }

    #info-label {
        font-size: 16px;
        color: #aaaaaa;
    }

    QTableWidget {
        background-color: #2a2a2a;
        border: 1px solid #444;
        gridline-color: #444;
        color: white;
        font-size: 16px;
    }
    QTableWidget QHeaderView::section {
        background-color: #333;
        padding: 15px;
        border: 1px solid #444;
        color: %(color)s;
        font-weight: bold;
        font-size: 18px;
    }
    QTableWidget::item {
        padding: 15px;
    }

    #stat-value {
        font-size: 36px;
        font-weight: bold;
        color: %(color)s;
    }

    #stat-label {
        font-size: 14px;
        color: #aaaaaa;
    }
"""


class ColorChooserPage(QWidget):
    color_changed = Signal(str)
    continue_clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setSpacing(30)
        layout.setContentsMargins(50, 50, 50, 50)

        # Continue button
        self.continue_button = QPushButton("choose a color ❤️")
        self.continue_button.setObjectName("ContinueButton")
        self.continue_button.clicked.connect(self.continue_clicked.emit)

        # Color grid
        color_grid = QGridLayout()
        color_grid.setSpacing(15)

        self.colors = {
            'Red': '#E53935',
            'Blue': '#1E88E5',
            'Green': '#43A047',
            'Yellow': '#FDD835',
            'Purple': '#8E24AA',
            'Orange': '#FB8C00',
            'Pink': '#EC407A',
            'White': '#FFFFFF'
        }

        self.color_buttons = []
        positions = [(i, j) for i in range(2) for j in range(4)]

        for pos, (name, code) in zip(positions, self.colors.items()):
            button = QPushButton(name)
            button.setObjectName("ColorButton")
            button.setProperty("color_code", code)
            button.setStyleSheet(f"color: {code};")
            button.clicked.connect(lambda checked, c=code: self.select_color(c))
            color_grid.addWidget(button, pos[0], pos[1])
            self.color_buttons.append(button)

        layout.addWidget(self.continue_button)
        layout.addLayout(color_grid)

        # Select white by default
        self.select_color('#FFFFFF')

    def select_color(self, color):
        self.color_changed.emit(color)
        # Update button styles to show selection
        for button in self.color_buttons:
            if button.property("color_code") == color:
                button.setStyleSheet(f"""
                    background-color: {color};
                    color: #212121;
                    border: 2px solid {color};
                    font-weight: bold;
                """)
            else:
                code = button.property("color_code")
                button.setStyleSheet(f"color: {code};")


class DLSInputPage(QWidget):
    back_requested = Signal()
    run_requested = Signal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)

        # Title
        title = QLabel("Depth-Limited Search - Input")
        title.setObjectName("themed-label")
        title.setAlignment(Qt.AlignCenter)

        # Parameters section
        params_widget = QWidget()
        params_layout = QHBoxLayout(params_widget)

        start_label = QLabel("Start Node:")
        start_label.setObjectName("themed-label-small")
        self.start_input = QLineEdit("A")
        self.start_input.setObjectName("themed-input")
        self.start_input.setFixedWidth(100)

        goal_label = QLabel("Goal Node:")
        goal_label.setObjectName("themed-label-small")
        self.goal_input = QLineEdit("I")
        self.goal_input.setObjectName("themed-input")
        self.goal_input.setFixedWidth(100)

        depth_label = QLabel("Depth Limit:")
        depth_label.setObjectName("themed-label-small")
        self.depth_input = QLineEdit("2")
        self.depth_input.setObjectName("themed-input")
        self.depth_input.setFixedWidth(100)

        params_layout.addStretch()
        params_layout.addWidget(start_label)
        params_layout.addWidget(self.start_input)
        params_layout.addSpacing(20)
        params_layout.addWidget(goal_label)
        params_layout.addWidget(self.goal_input)
        params_layout.addSpacing(20)
        params_layout.addWidget(depth_label)
        params_layout.addWidget(self.depth_input)
        params_layout.addStretch()

        # Graph table
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        table_widget = QWidget()
        self.table_layout = QGridLayout(table_widget)
        self.table_layout.setSpacing(10)

        # Headers
        node_header = QLabel("Node Name")
        node_header.setObjectName("themed-label-small")
        node_header.setAlignment(Qt.AlignCenter)
        children_header = QLabel("Children (comma-separated)")
        children_header.setObjectName("themed-label-small")
        children_header.setAlignment(Qt.AlignCenter)

        self.table_layout.addWidget(node_header, 0, 0)
        self.table_layout.addWidget(children_header, 0, 1)

        scroll_area.setWidget(table_widget)

        self.node_rows = []

        # Add default nodes
        default_nodes = [
            ('A', 'B,C'),
            ('B', 'D,E'),
            ('C', 'F'),
            ('D', 'H'),
            ('E', 'F'),
            ('F', ''),
            ('H', 'I'),
            ('I', '')
        ]

        for name, children in default_nodes:
            self.add_node_row(name, children)

        # Table controls
        controls_layout = QHBoxLayout()
        add_button = QPushButton("➕ Add Node")
        remove_button = QPushButton("➖ Remove Node")
        add_button.setObjectName("table-control-button")
        remove_button.setObjectName("table-control-button")
        add_button.clicked.connect(self.add_node_row)
        remove_button.clicked.connect(self.remove_node_row)

        controls_layout.addStretch()
        controls_layout.addWidget(add_button)
        controls_layout.addWidget(remove_button)
        controls_layout.addStretch()

        # Error label
        self.error_label = QLabel("")
        self.error_label.setObjectName("error-label")
        self.error_label.setAlignment(Qt.AlignCenter)
        self.error_label.setVisible(False)

        # Navigation
        nav_layout = QHBoxLayout()
        back_button = QPushButton("< Back")
        back_button.setObjectName("BackButton")
        back_button.clicked.connect(self.back_requested.emit)

        run_button = QPushButton("▶ Run DLS Algorithm")
        run_button.setObjectName("RunButton")
        run_button.clicked.connect(self.on_run)

        nav_layout.addWidget(back_button)
        nav_layout.addStretch()
        nav_layout.addWidget(run_button)

        # Assemble layout
        main_layout.addWidget(title)
        main_layout.addWidget(params_widget)
        main_layout.addWidget(scroll_area)
        main_layout.addLayout(controls_layout)
        main_layout.addWidget(self.error_label)
        main_layout.addLayout(nav_layout)

    def add_node_row(self, name="", children=""):
        row_index = len(self.node_rows) + 1

        name_edit = QLineEdit(name)
        name_edit.setObjectName("themed-input")
        name_edit.setAlignment(Qt.AlignCenter)

        children_edit = QLineEdit(children)
        children_edit.setObjectName("themed-input")
        children_edit.setAlignment(Qt.AlignCenter)

        self.table_layout.addWidget(name_edit, row_index, 0)
        self.table_layout.addWidget(children_edit, row_index, 1)

        self.node_rows.append({'name': name_edit, 'children': children_edit})

    def remove_node_row(self):
        if not self.node_rows:
            return
        row = self.node_rows.pop()
        self.table_layout.removeWidget(row['name'])
        self.table_layout.removeWidget(row['children'])
        row['name'].deleteLater()
        row['children'].deleteLater()

    def on_run(self):
        try:
            # Build graph
            graph = {}
            for row in self.node_rows:
                node_name = row['name'].text().strip()
                if not node_name:
                    raise ValueError("All nodes must have names")
                children_text = row['children'].text().strip()
                children = [c.strip() for c in children_text.split(',') if c.strip()]
                graph[node_name] = children

            start = self.start_input.text().strip()
            goal = self.goal_input.text().strip()
            depth_limit = int(self.depth_input.text().strip())

            if not start or not goal:
                raise ValueError("Start and goal nodes must be specified")
            if start not in graph:
                raise ValueError(f"Start node '{start}' not found in graph")
            if depth_limit < 0:
                raise ValueError("Depth limit must be non-negative")

            self.error_label.setVisible(False)
            self.run_requested.emit({
                'graph': graph,
                'start': start,
                'goal': goal,
                'depth_limit': depth_limit
            })
        except ValueError as e:
            self.error_label.setText(str(e))
            self.error_label.setVisible(True)


class DLSOutputPage(QWidget):
    back_requested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(50, 50, 50, 50)
        main_layout.setSpacing(20)

        # Title
        title = QLabel("Depth-Limited Search - Output")
        title.setObjectName("themed-label")
        title.setAlignment(Qt.AlignCenter)

        # Status box
        self.status_widget = QWidget()
        self.status_widget.setObjectName("status-box")
        status_layout = QVBoxLayout(self.status_widget)

        self.status_label = QLabel("Goal Found!")
        self.status_label.setObjectName("result-label")
        self.status_label.setAlignment(Qt.AlignCenter)

        self.info_label = QLabel("")
        self.info_label.setObjectName("info-label")
        self.info_label.setAlignment(Qt.AlignCenter)

        status_layout.addWidget(self.status_label)
        status_layout.addWidget(self.info_label)

        # Path section
        path_title = QLabel("Search Path:")
        path_title.setObjectName("themed-label-small")
        self.path_label = QLabel("")
        self.path_label.setWordWrap(True)
        self.path_label.setStyleSheet("font-size: 16px; padding: 10px;")

        # Execution steps table
        steps_title = QLabel("Execution Steps:")
        steps_title.setObjectName("themed-label-small")

        self.steps_table = QTableWidget()
        self.steps_table.setColumnCount(3)
        self.steps_table.setHorizontalHeaderLabels(["Step", "Node (Depth)", "Action"])
        self.steps_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.steps_table.verticalHeader().setVisible(False)
        self.steps_table.setEditTriggers(QTableWidget.NoEditTriggers)

        # Statistics
        stats_widget = QWidget()
        stats_layout = QHBoxLayout(stats_widget)

        self.visited_value = QLabel("0")
        self.visited_value.setObjectName("stat-value")
        self.visited_value.setAlignment(Qt.AlignCenter)
        visited_label = QLabel("Nodes Visited")
        visited_label.setObjectName("stat-label")
        visited_label.setAlignment(Qt.AlignCenter)

        self.depth_value = QLabel("0")
        self.depth_value.setObjectName("stat-value")
        self.depth_value.setAlignment(Qt.AlignCenter)
        depth_label = QLabel("Depth Limit")
        depth_label.setObjectName("stat-label")
        depth_label.setAlignment(Qt.AlignCenter)

        self.steps_value = QLabel("0")
        self.steps_value.setObjectName("stat-value")
        self.steps_value.setAlignment(Qt.AlignCenter)
        steps_label = QLabel("Total Steps")
        steps_label.setObjectName("stat-label")
        steps_label.setAlignment(Qt.AlignCenter)

        for val, lbl in [(self.visited_value, visited_label),
                         (self.depth_value, depth_label),
                         (self.steps_value, steps_label)]:
            container = QWidget()
            container_layout = QVBoxLayout(container)
            container_layout.addWidget(val)
            container_layout.addWidget(lbl)
            stats_layout.addWidget(container)

        # Navigation buttons
        nav_layout = QHBoxLayout()

        back_button = QPushButton("< Back to Input")
        back_button.setObjectName("BackButton")
        back_button.clicked.connect(self.back_requested.emit)

        self.exit_button = QPushButton("✕ Exit")
        self.exit_button.setObjectName("BackButton")
        self.exit_button.setStyleSheet("background-color: #E53935;color: #FFFFFF")  # Red color for exit

        nav_layout.addWidget(back_button)
        nav_layout.addStretch()
        nav_layout.addWidget(self.exit_button)

        # Assemble layout
        main_layout.addWidget(title)
        main_layout.addWidget(self.status_widget)
        main_layout.addWidget(path_title)
        main_layout.addWidget(self.path_label)
        main_layout.addWidget(steps_title)
        main_layout.addWidget(self.steps_table)
        main_layout.addWidget(stats_widget)
        main_layout.addLayout(nav_layout)

    def display_results(self, results):
        # Update status
        if results['goal_found']:
            self.status_label.setText("✓ Goal Found!")
            self.info_label.setText(f"Goal reached at depth {len(results['path']) - 1}")
        else:
            self.status_label.setText("✗ Goal Not Found")
            if results['cutoff_occurred']:
                self.info_label.setText("Search was cut off due to depth limit")
            else:
                self.info_label.setText("Goal does not exist in explored portion")

        # Update path
        path_str = " → ".join(results['path'])
        self.path_label.setText(path_str)

        # Update steps table
        self.steps_table.setRowCount(len(results['execution_steps']))
        for i, step in enumerate(results['execution_steps']):
            step_num = QTableWidgetItem(str(i + 1))
            step_num.setTextAlignment(Qt.AlignCenter)

            node_info = QTableWidgetItem(f"{step['node']} (depth {step['depth']})")
            node_info.setTextAlignment(Qt.AlignCenter)

            action_map = {
                'goal_found': '🎯 Goal Found',
                'expanded': '📂 Expanded',
                'cutoff': '✂️ Cut Off',
                'visiting': '👁️ Visiting'
            }
            action = QTableWidgetItem(action_map.get(step['action'], step['action']))
            action.setTextAlignment(Qt.AlignCenter)

            self.steps_table.setItem(i, 0, step_num)
            self.steps_table.setItem(i, 1, node_info)
            self.steps_table.setItem(i, 2, action)

        # Update statistics
        self.visited_value.setText(str(len(results['visited_nodes'])))
        self.depth_value.setText(str(results['depth_limit']))
        self.steps_value.setText(str(len(results['execution_steps'])))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DLS Algorithm Visualizer")
        self.setWindowFlags(Qt.FramelessWindowHint)  # Remove window frame
        self.theme_color = "#FFFFFF"

        # Create pages
        self.stack = QStackedWidget()
        self.color_page = ColorChooserPage()
        self.input_page = DLSInputPage()
        self.output_page = DLSOutputPage()

        self.stack.addWidget(self.color_page)
        self.stack.addWidget(self.input_page)
        self.stack.addWidget(self.output_page)

        self.setCentralWidget(self.stack)

        # Connect signals
        self.color_page.color_changed.connect(self.update_theme_color)
        self.color_page.continue_clicked.connect(lambda: self.stack.setCurrentWidget(self.input_page))
        self.input_page.back_requested.connect(lambda: self.stack.setCurrentWidget(self.color_page))
        self.input_page.run_requested.connect(self.run_dls_algorithm)
        self.output_page.back_requested.connect(lambda: self.stack.setCurrentWidget(self.input_page))
        self.output_page.exit_button.clicked.connect(self.close)  # Connect exit button

        # Apply initial theme
        self.update_theme_color(self.theme_color)

    def update_theme_color(self, color):
        self.theme_color = color
        self.setStyleSheet(STYLESHEET.replace("%(color)s", self.theme_color))

    def run_dls_algorithm(self, data):
        # Extract data from the input page
        graph = data['graph']
        start = data['start']
        goal = data['goal']
        depth_limit = data['depth_limit']

        # Run the imported DLS algorithm
        results = dls(graph, start, goal, depth_limit)

        # Display the results on the output page
        self.output_page.display_results(results)
        self.stack.setCurrentWidget(self.output_page)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.showMaximized()  # Show in fullscreen/maximized mode
    sys.exit(app.exec())
