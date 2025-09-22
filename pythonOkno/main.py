import tkinter as tk
from tkinter import ttk, messagebox, filedialog

class MyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Мое первое приложение")
        self.root.geometry("600x400")
        self.root.resizable(True, True)
        
        # Создаем меню
        self.create_menu()
        
        # Создаем основную структуру
        self.create_widgets()
        
    def create_menu(self):
        menubar = tk.Menu(self.root)
        
        # Меню "Файл"
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Открыть", command=self.open_file)
        file_menu.add_command(label="Сохранить", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Выход", command=self.root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)
        
        # Меню "Помощь"
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="О программе", command=self.about)
        menubar.add_cascade(label="Помощь", menu=help_menu)
        
        self.root.config(menu=menubar)
    
    def create_widgets(self):
        # Создаем фреймы для организации интерфейса
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Настройка весов строк и столбцов для растягивания
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Метка и поле ввода
        ttk.Label(main_frame, text="Имя:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(main_frame, width=30)
        self.name_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
        
        # Выпадающий список
        ttk.Label(main_frame, text="Город:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.city_var = tk.StringVar()
        city_combo = ttk.Combobox(main_frame, textvariable=self.city_var, 
                                 values=["Москва", "Санкт-Петербург", "Новосибирск", "Екатеринбург"])
        city_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        city_combo.set("Москва")
        
        # Чекбоксы
        self.var1 = tk.BooleanVar()
        self.var2 = tk.BooleanVar()
        ttk.Checkbutton(main_frame, text="Опция 1", variable=self.var1).grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Checkbutton(main_frame, text="Опция 2", variable=self.var2).grid(row=2, column=1, sticky=tk.W, pady=5)
        
        # Радиокнопки
        self.radio_var = tk.StringVar(value="A")
        ttk.Label(main_frame, text="Выберите вариант:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Radiobutton(main_frame, text="Вариант A", variable=self.radio_var, value="A").grid(row=3, column=1, sticky=tk.W, pady=2)
        ttk.Radiobutton(main_frame, text="Вариант B", variable=self.radio_var, value="B").grid(row=4, column=1, sticky=tk.W, pady=2)
        
        # Текстовое поле с прокруткой
        ttk.Label(main_frame, text="Комментарий:").grid(row=5, column=0, sticky=tk.NW, pady=5)
        text_frame = ttk.Frame(main_frame)
        text_frame.grid(row=5, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.text_area = tk.Text(text_frame, width=40, height=5, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=scrollbar.set)
        
        self.text_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Кнопки
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Сохранить", command=self.save_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Очистить", command=self.clear_data).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Показать данные", command=self.show_data).pack(side=tk.LEFT, padx=5)
        
        # Прогресс-бар
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Статус бар
        self.status_var = tk.StringVar(value="Готов")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E))
    
    def open_file(self):
        filename = filedialog.askopenfilename(
            title="Открыть файл",
            filetypes=(("Текстовые файлы", "*.txt"), ("Все файлы", "*.*"))
        )
        if filename:
            self.status_var.set(f"Открыт файл: {filename}")
            messagebox.showinfo("Файл", f"Выбран файл: {filename}")
    
    def save_file(self):
        filename = filedialog.asksaveasfilename(
            title="Сохранить файл",
            defaultextension=".txt",
            filetypes=(("Текстовые файлы", "*.txt"), ("Все файлы", "*.*"))
        )
        if filename:
            self.status_var.set(f"Сохранен файл: {filename}")
    
    def save_data(self):
        self.progress.start()
        self.status_var.set("Сохранение данных...")
        # Имитация долгой операции
        self.root.after(2000, self.save_complete)
    
    def save_complete(self):
        self.progress.stop()
        self.status_var.set("Данные сохранены")
        messagebox.showinfo("Успех", "Данные успешно сохранены!")
    
    def clear_data(self):
        self.name_entry.delete(0, tk.END)
        self.city_var.set("Москва")
        self.var1.set(False)
        self.var2.set(False)
        self.radio_var.set("A")
        self.text_area.delete(1.0, tk.END)
        self.status_var.set("Данные очищены")
    
    def show_data(self):
        data = f"""
Имя: {self.name_entry.get()}
Город: {self.city_var.get()}
Опция 1: {'Да' if self.var1.get() else 'Нет'}
Опция 2: {'Да' if self.var2.get() else 'Нет'}
Вариант: {self.radio_var.get()}
Комментарий: {self.text_area.get(1.0, tk.END).strip()}
        """
        messagebox.showinfo("Введенные данные", data)
    
    def about(self):
        messagebox.showinfo("О программе", 
                           "Мое первое оконное приложение\nВерсия 1.0\nСоздано на Python с tkinter")

def main():
    root = tk.Tk()
    app = MyApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()