from PyQt5.QtWidgets import ( QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QPushButton, QSlider, QComboBox,
    QLabel, QGroupBox
)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QPainter, QColor, QBrush, QPen
import random
from sorts import BubbleSort, InsertionSort, MergeSort, QuickSort
from benchmark import BenchmarkWindow
class SortingWgt(QWidget):
    step_changed = pyqtSignal(int, int)
    def __init__(self):
        super().__init__()
        self.data=[]
        self.steps=[]
        self.current_step=0
        self.is_play=False

        self.timer=QTimer()
        self.timer.timeout.connect(self.next_step)
        self.delay=100 
        self.setMinimumSize(400,300)

        self.data2=[]
        self.steps2=[]
        self.current_step2=0
        self.mode="одиночный"
        self.alg_name1="Алгоритм 1"
        self.alg_name2="Алгоритм 2"

    def set_data(self, data):
        self.data=data[:]
        self.steps=[]
        self.current_step=0
        self.is_play=False
        self.timer.stop()
        self.update()
    def set_steps(self,steps):
        self.steps=steps
        self.current_step=0
        self.update()
    def set_delay(self, delay):
        self.delay=delay
        if self.is_play:
            self.timer.stop()
            self.timer.start(self.delay)
    def start_animation(self):
        if not self.steps:
            return
        if self.current_step>=len(self.steps)-1:
            self.current_step=0
        self.is_play=True
        self.timer.start(self.delay)
    def pause_animation(self):
        self.is_play=False
        self.timer.stop()
    def next_step(self):
        if self.mode == "соревнование":
            self.next_step_dual()
            return
    
        if not self.steps:
            return
        if self.current_step < len(self.steps) - 1:
            self.current_step += 1
            self.update()
            self.step_changed.emit(self.current_step, len(self.steps))
        else:
            self.is_play = False
            self.timer.stop()
            self.update()
    def reset_animation(self):
        self.is_play=False
        self.timer.stop()
        self.current_step=0
        self.update()
    
    def set_dual_mode(self, data, data2, steps, steps2, name, name2):
        self.data=data[:]
        self.data2=data2[:]
        self.steps=steps
        self.steps2=steps2
        self.current_step=0
        self.current_step2=0
        self.alg_name1=name
        self.alg_name2=name2
        self.mode="соревнование"
        self.is_play=False
        self.timer.stop()
        self.update()
    def dual_mode(self):
        self.mode = "соревнование"
        if self.data:
            self.data2 = self.data[:]
        self.update()
    def single_mode(self):
        self.mode="одиночный"
        self.steps2=[]
        self.data2=[]
        self.update()

    def next_step_dual(self):
        if not self.steps or not self.steps2:
            return 
        if self.current_step<len(self.steps)-1:
            self.current_step+=1
        if self.current_step2<len(self.steps2)-1:
            self.current_step2+=1
        self.update()

        finish1=self.current_step>=len(self.steps)-1
        finish2=self.current_step2>=len(self.steps2)-1

        if finish1 and finish2:
            self.is_play=False
            self.timer.stop()
            return False
        return True  
    
    def paintEvent(self, event):
        if not self.data:
            return
        painter=QPainter(self)

        if self.mode=="соревнование":
            self.draw_dual(painter)
        else:
            if self.steps and self.current_step < len(self.steps):
                data = self.steps[self.current_step].array
                compare_indices = self.steps[self.current_step].compare_indices
                swap_indices = self.steps[self.current_step].swap_indices
            else:
                data = self.data
                compare_indices = []
                swap_indices = []
            
            self.draw_single(painter, data, compare_indices, swap_indices,0,self.width(),self.height(), " " )

    def draw_dual(self,painter):
        width=self.width()
        height=self.height()

        mid=width//2
        if self.steps and self.current_step<len(self.steps):
            data=self.steps[self.current_step].array
            compare1=self.steps[self.current_step].compare_indices
            swap1=self.steps[self.current_step].swap_indices
        else:
            data=self.data
            compare1=[]
            swap1=[]

        if self.steps2 and self.current_step2<len(self.steps2):
            data2=self.steps2[self.current_step2].array
            compare2=self.steps2[self.current_step2].compare_indices
            swap2=self.steps2[self.current_step2].swap_indices
        else:
            data2=self.data[:]
            compare2=[]
            swap2=[]
        painter.setPen(QPen(QColor(100, 100, 100), 2, Qt.DashLine))
        painter.drawLine(mid, 40, mid, height - 10)
        self.draw_single(painter, data, compare1, swap1, 0, mid, height, self.alg_name1)
        self.draw_single(painter, data2, compare2, swap2, mid,width, height, self.alg_name2)


    def draw_single(self, painter, data, compare_indices, swap_indices, start,end,height, name):
        n=len(data)
        if n==0:
            return
        painter.setPen(QColor(0,0,0))
        painter.drawText(start+10, 30, name)
        max_val=max(data)
        region_width=end-start
        col_width=region_width/n
        padding=2
        for i, value in enumerate(data):
            if i in compare_indices:
                color=QColor(153, 50, 204)
            elif i in swap_indices:
                color=QColor(206, 50, 100)
            else:
                color=QColor(247,143,167)
            painter.setBrush(QBrush(color))
            col_height = int((value / max_val) * (height - 60))
            x = int(start + i * col_width + padding / 2)
            y = int(height - col_height - 40)
            w = int(col_width - padding)
            h = int(col_height)
        
            painter.drawRect(x, y, w, h)
class ControlPanel(QWidget):
    def __init__(self):
        super().__init__()
        self.setMinimumWidth(220)
        layout=QVBoxLayout(self)
        layout.setSpacing(8)

        title=QLabel("УПРАВЛЕНИЕ")
        layout.addWidget(title)
        layout.addWidget(QLabel("Режим:"))
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Обычный", "Соревнование"])
        self.mode_combo.setCurrentIndex(0)
        layout.addWidget(self.mode_combo)
        layout.addWidget(QLabel("Алгоритм 1: "))
        self.algo_combo=QComboBox()
        self.algo_combo.addItems(['Пузырек','Вставки','Слияние','Быстрая'])
        layout.addWidget(self.algo_combo)
        layout.addWidget(QLabel("Алгоритм 2: "))
        self.algo_combo2=QComboBox()
        self.algo_combo2.setCurrentIndex(1)
        self.algo_combo2.addItems(['Пузырек','Вставки','Слияние','Быстрая'])
        
        layout.addWidget(self.algo_combo2)

        layout.addWidget(QLabel("Размер: "))
        self.size_slider=QSlider(Qt.Horizontal)
        self.size_slider.setMinimum(10)
        self.size_slider.setMaximum(80)
        self.size_slider.setValue(10)
        self.size_slider.setTickInterval(10)
        self.size_slider.setTickPosition(QSlider.TicksBelow)
        layout.addWidget(self.size_slider)
        self.size_label=QLabel('10')
        self.size_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.size_label)

        layout.addWidget(QLabel("Скорость"))
        self.speed_slider=QSlider(Qt.Horizontal)
        self.speed_slider.setMinimum(1)
        self.speed_slider.setMaximum(10)
        self.speed_slider.setValue(5)
        layout.addWidget(self.speed_slider)
        self.speed_label=QLabel('5')
        self.speed_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.speed_label)

        self.generate_btn=QPushButton("Сгенерировать")
        self.generate_btn.setStyleSheet("""
            QPushButton{
                background-color:#f78fa7;
                color:black;
                padding:8px;
                font-weight:bold;
                }
        """)
        layout.addWidget(self.generate_btn)
        layout.addSpacing(10)
        self.benchmark_btn = QPushButton("Бенчмарк")
        self.benchmark_btn.setStyleSheet("""
            QPushButton {
                background-color: #000080;
                color: white;
                padding: 8px;
                font-weight: bold;
            }
        """)
        layout.addWidget(self.benchmark_btn)
        layout.addSpacing(10)
        row1=QHBoxLayout()
        self.start_btn=QPushButton("Старт")
        row1.addWidget(self.start_btn)
        layout.addLayout(row1)
        row2=QHBoxLayout()
        self.step_btn=QPushButton("Шаг")
        self.pause_btn=QPushButton("Пауза")
        self.reset_btn=QPushButton("Сброс")
        row2.addWidget(self.step_btn)
        row2.addWidget(self.pause_btn)
        row2.addWidget(self.reset_btn)
        layout.addLayout(row2)

        self.info_group=QGroupBox("ИНФОРМАЦИЯ")
        info_layout=QVBoxLayout(self.info_group)
        self.comparisons_label=QLabel("Сравнений: 0")
        self.swaps_label=QLabel("Обменов: 0")
        self.step_label=QLabel("Шаг: 0/0")
        info_layout.addWidget(self.comparisons_label)
        info_layout.addWidget(self.swaps_label)
        info_layout.addWidget(self.step_label)
        layout.addWidget(self.info_group)
        layout.addStretch()

        self.size_slider.valueChanged.connect(
            lambda v: self.size_label.setText(str(v))
        )
        self.speed_slider.valueChanged.connect(
            lambda v: self.speed_label.setText(str(v))
        )
    def get_mode(self):
        return self.mode_combo.currentText()
    
    def get_size(self):
        return self.size_slider.value()

    def get_algorithm(self):
        return self.algo_combo.currentText()

    def get_algorithm2(self):
        return self.algo_combo2.currentText()
    
    def get_selected_algorithm(self):
        algorythms={
            "Пузырек": BubbleSort,
            "Вставки":InsertionSort,
            "Слияние":MergeSort,
            "Быстрая":QuickSort
        }
        return algorythms[self.algo_combo.currentText()]
    
    def get_selected_algorithm2(self):
        algorythms={
            "Пузырек": BubbleSort,
            "Вставки":InsertionSort,
            "Слияние":MergeSort,
            "Быстрая":QuickSort
        }
        return algorythms[self.algo_combo2.currentText()]
    
    def get_speed(self):
        value=self.speed_slider.value()
        return int(300/value) if value>0 else 30

class MainWindow(QMainWindow):
    #конструктор с вызовом конструктора родительского класса
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Визуализация алгоритмов сортировки")
        self.setGeometry(100, 100, 1000,600)

        central=QWidget()
        self.setCentralWidget(central)
        layout=QHBoxLayout(central)

        self.sort_widget=SortingWgt()
        layout.addWidget(self.sort_widget,stretch=3)

        self.control_panel=ControlPanel()
        layout.addWidget(self.control_panel, stretch=1)

        self.current_sorter=None

        
        self.control_panel.generate_btn.clicked.connect(self.generate_array)
        self.control_panel.size_slider.valueChanged.connect(self.generate_array)
        self.control_panel.start_btn.clicked.connect(self.start_or_race)
        self.control_panel.pause_btn.clicked.connect(self.pause_sort)
        self.control_panel.step_btn.clicked.connect(self.step_sort)
        self.control_panel.reset_btn.clicked.connect(self.reset_sort)
        self.control_panel.speed_slider.valueChanged.connect(self.on_speed_change)
        self.control_panel.mode_combo.currentTextChanged.connect(self.on_mode_changed)
        self.generate_array()
        self.benchmark_window = None
        self.control_panel.benchmark_btn.clicked.connect(self.open_benchmark)
        self.sort_widget.step_changed.connect(self.on_step_changed)
    def generate_array(self):
        size=self.control_panel.size_slider.value()
        data=random.sample(range(1, size*3), size)
        self.sort_widget.data=data[:]
        if self.sort_widget.mode=="соревнование":
            self.sort_widget.data2=data[:]
        self.sort_widget.steps=[]
        self.sort_widget.steps2=[]
        self.current_sorter=None
        self.current_sorter1=None
        self.current_sorter2=None
        self.sort_widget.update()
        self.control_panel.comparisons_label.setText("Сравнений: 0")
        self.control_panel.swaps_label.setText("Обменов: 0")
        self.control_panel.step_label.setText("Шаг: 0 / 0")

    def on_speed_change(self):
        delay=self.control_panel.get_speed()
        self.sort_widget.set_delay(delay)
    
    def on_step_changed(self, current_step, total_steps):
        self.control_panel.step_label.setText(
            f"Шаг: {current_step} / {total_steps - 1}"
        )
        
        if self.current_sorter:
            self.control_panel.comparisons_label.setText(
                f"Сравнений: {self.current_sorter.compares}"
            )
            self.control_panel.swaps_label.setText(
                f"Обменов: {self.current_sorter.swaps}"
            )
    def start_sort(self):
        if not self.sort_widget.data:
            self.generate_array()
            return
    
        if not self.sort_widget.steps:
            self.prepare_sort()
        self.sort_widget.start_animation()

    def pause_sort(self):
        self.sort_widget.pause_animation()

    def step_sort(self):
        if not self.sort_widget.steps:
            self.prepare_sort()
        self.sort_widget.next_step()
        self.update_info()

    def reset_sort(self):
        self.sort_widget.reset_animation()
        self.sort_widget.steps=[]
        self.current_sorter=None

        self.sort_widget.set_data(self.sort_widget.data)
        self.control_panel.comparisons_label.setText("Сравнений: 0")
        self.control_panel.swaps_label.setText("Обменов: 0")
        self.control_panel.step_label.setText("Шаг: 0/0")

    def prepare_sort(self):
        data=self.sort_widget.data[:]
        algo_class=self.control_panel.get_selected_algorithm()
        self.current_sorter=algo_class(data)
        steps=self.current_sorter.run_to_completion()
        self.sort_widget.set_steps(steps)
        self.update_info()

    def on_mode_changed(self):
        mode = self.control_panel.get_mode()
        if mode == "Обычный":
            self.sort_widget.single_mode()
            self.control_panel.info_group.show()
        else:
            self.sort_widget.dual_mode()
            self.control_panel.info_group.hide()
        self.generate_array()
    def start_or_race(self):
        mode = self.control_panel.get_mode()
        if mode == "Соревнование":
            self.start_race()
        else:
            self.start_sort()
    def start_race(self):
        if not self.sort_widget.data:
            self.generate_array()
            return
        
        data=self.sort_widget.data[:]
        alg1_class=self.control_panel.get_selected_algorithm()
        alg2_class=self.control_panel.get_selected_algorithm2()

        name1=self.control_panel.get_algorithm()
        name2=self.control_panel.get_algorithm2()

        sorter1=alg1_class(data)
        sorter2=alg2_class(data)

        steps1=sorter1.run_to_completion()
        steps2=sorter2.run_to_completion()

        self.current_sorter1=sorter1
        self.current_sorter2=sorter2

        self.sort_widget.set_dual_mode(data, data, steps1, steps2, name1, name2) 
        self.sort_widget.is_play=True
        self.sort_widget.timer.start(self.control_panel.get_speed()) 

    def update_info(self):
        if self.current_sorter:
            self.control_panel.comparisons_label.setText(f"Сравнений: {self.current_sorter.compares}")
            self.control_panel.swaps_label.setText(f"Обменов: {self.current_sorter.swaps}")
        
        total_steps=len(self.sort_widget.steps)
        current=self.sort_widget.current_step
        if total_steps>0:
            self.control_panel.step_label.setText(f"Шаг:{current}/{total_steps-1}")
        else:
            self.control_panel.step_label.setText("Шаг: 0/0")

            
    def open_benchmark(self):
        if self.benchmark_window is None:
            self.benchmark_window=BenchmarkWindow(self)
        self.benchmark_window.show()
        self.benchmark_window.raise_()