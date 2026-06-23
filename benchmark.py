from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QComboBox, QLabel, QTableWidget,
    QTableWidgetItem, QHeaderView, QApplication
)
from PyQt5.QtGui import QColor
from sorts import BubbleSort,InsertionSort,MergeSort,QuickSort
import random
import time
class BenchmarkWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Бенчмарк сортировок")
        self.setGeometry(200, 200, 800, 600)
        central=QWidget()
        self.setCentralWidget(central)
        layout=QVBoxLayout(central)

        control_layout=QHBoxLayout()
        control_layout.addWidget(QLabel("Размер массива"))
        self.size_combo=QComboBox()
        self.size_combo.addItems(['50', '100', '500', '1000'])
        control_layout.addWidget(self.size_combo)

        self.run_btn=QPushButton("Запустить бенчмарк")
        self.run_btn.clicked.connect(self.run_benchmark)
        control_layout.addWidget(self.run_btn)
        control_layout.addStretch()
        layout.addLayout(control_layout)

        self.table=QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Алгоритм", "Время(мс)", "Сравнения", "Обмены", "Результат"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        self.status_label=QLabel("Готов к работе")
        layout.addWidget(self.status_label)
    
    def run_benchmark(self):
        size=int(self.size_combo.currentText())

        self.run_btn.setEnabled(False)
        QApplication.processEvents()
        data=random.sample(range(1, size*3), size)
        algorythms=[
            ("Пузырек", BubbleSort),
            ("Вставки",InsertionSort),
            ("Слияние",MergeSort),
            ("Быстрая",QuickSort)
        ]

        res=[]
        for name, algo_class in algorythms:
            start=time.perf_counter()
            sorter=algo_class(data)
            steps=sorter.run_to_completion()
            end=time.perf_counter()
        
            res.append({'name':name, 'time': (end-start)*1000, 'comparisons':sorter.compares, 'swaps':sorter.swaps, 'steps':len(steps)})

            self.status_label.setText(f"{name} завершен")
        QApplication.processEvents()
        self.display_results(res)
        self.run_btn.setEnabled(True)
        self.status_label.setText("Бенчмарк завершен")

    def display_results(self, res):
        self.table.setRowCount(len(res))

        min_time=min(i['time'] for i in res)

        for i,res in enumerate(res):
            self.table.setItem(i,0,QTableWidgetItem(res['name']))

            time_item=QTableWidgetItem(f'{res['time']:.2f}')
            if res['time']==min_time:
                time_item.setBackground(QColor(144, 238,144))
            self.table.setItem(i, 1, time_item)

            self.table.setItem(i, 2, QTableWidgetItem(str(res['comparisons'])))
            self.table.setItem(i, 3, QTableWidgetItem(str(res['swaps'])))

            if res['time']==min_time:
                self.table.setItem(i, 4, QTableWidgetItem("Самый быстрый"))
            else:
                ratio=res['time']/min_time
                self.table.setItem(i, 4, QTableWidgetItem(f"Медленнее в {ratio:.1f}"))
