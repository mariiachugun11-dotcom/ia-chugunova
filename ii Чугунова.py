import tkinter as tk
from tkinter import messagebox
import json
import random

# --- База данных цитат для генерации ---
QUOTES_DATABASE = [
    {"author": "Антуан де Сент-Экзюпери", "theme": "important", "text": "«Зорко одно лишь сердце. Самого главного глазами не увидишь»."},
    {"author": "Антуан де Сент-Экзюпери", "theme": "love", "text": "«Ты навсегда в ответе за всех, кого приручил»."},
    {"author": "Антуан де Сент-Экзюпери", "theme": "love", "text": "«Встал поутру, умылся, привел себя в порядок — и сразу же приведи в порядок свою планету»."},
    {"author": "Антуан де Сент-Экзюпери", "theme": "childhood", "text": "«Все взрослые сначала были детьми, только мало кто из них об этом помнит»."},
    {"author": "Антуан де Сент-Экзюпери", "theme": "important", "text": "«С каждого надо спрашивать то, что он может дать. Власть прежде всего должна быть разумной»."},
    {"author": "Лев Толстой", "theme": "life", "text": "«Все думают изменить мир, но никто не думает изменить себя»."},
]

def load_tasks():
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_tasks(task_list):
    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(task_list, file, ensure_ascii=False, indent=4)

def update_listbox(filtered_tasks=None):
    """Обновляет ListBox. Если передан список filtered_tasks, показывает его. Иначе — показывает весь список tasks."""
    task_listbox.delete(0, tk.END)
    # Определяем источник данных для отображения
    display_tasks = filtered_tasks if filtered_tasks is not None else tasks
    for task in display_tasks:
        # Форматируем строку для красоты
        display_text = f"{task['author']} | {task['theme'].upper()} | {task['text']}"
        task_listbox.insert(tk.END, display_text)

def add_task():
    """Выбирает случайную цитату из базы и добавляет её в основной список."""
    new_quote = random.choice(QUOTES_DATABASE)
    
    # Проверяем на дубликаты (по тексту), чтобы не добавлять одно и то же дважды
    is_duplicate = any(quote['text'] == new_quote['text'] for quote in tasks)
    
    if not is_duplicate:
        tasks.append(new_quote)
        update_listbox() # Обновляем полный список после добавления
        save_tasks(tasks)
    else:
        messagebox.showinfo("Информация", "Такая цитата уже есть в списке!")

def remove_task():
    selected_indices = task_listbox.curselection()
    if selected_indices:
        # Удаляем с конца, чтобы индексы не сбились
        for index in sorted(selected_indices, reverse=True):
            tasks.pop(index)
        update_listbox()
        save_tasks(tasks)
    else:
        messagebox.showwarning("Предупреждение", "Выберите цитату для удаления")

def filter_tasks():
    """Фильтрует список задач по введенным в поля данным."""
    author_filter = entry_author.get().strip().lower()
    theme_filter = entry_theme.get().strip().lower()
    text_filter = entry_text.get().strip().lower()
    
    filtered = []
    
    for task in tasks:
        # Проверяем условия. Если фильтр не задан (пустая строка), условие считается True.
        match_author = (author_filter == "") or (author_filter in task['author'].lower())
        match_theme = (theme_filter == "") or (theme_filter in task['theme'].lower())
        match_text = (text_filter == "") or (text_filter in task['text'].lower())
        
        if match_author and match_theme and match_text:
            filtered.append(task)
    
    update_listbox(filtered)


# --- Основная логика программы ---
tasks = load_tasks()

root = tk.Tk()
root.title("Генератор и фильтр цитат")
root.geometry("600x450")

# --- Фрейм для полей фильтрации ---
filter_frame = tk.Frame(root)
filter_frame.pack(pady=10, fill=tk.X)

tk.Label(filter_frame, text="Автор:").grid(row=0, column=0, padx=5)
entry_author = tk.Entry(filter_frame, width=20)
entry_author.grid(row=0, column=1, padx=5)

tk.Label(filter_frame, text="Тема:").grid(row=0, column=2, padx=5)
entry_theme = tk.Entry(filter_frame, width=20)
entry_theme.grid(row=0, column=3, padx=5)

tk.Label(filter_frame, text="Текст:").grid(row=0, column=4, padx=5)
entry_text = tk.Entry(filter_frame, width=20)
entry_text.grid(row=0, column=5, padx=5)

btn_filter = tk.Button(filter_frame, text="Фильтровать", command=filter_tasks)
btn_filter.grid(row=0, column=6, padx=10)


# --- Список цитат ---
task_listbox = tk.Listbox(root, width=80, height=15)
task_listbox.pack(pady=20)

# --- Кнопки управления ---
btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

btn_add = tk.Button(btn_frame, text="Сгенерировать цитату", command=add_task)
btn_add.pack(side=tk.LEFT, padx=5)

btn_remove = tk.Button(btn_frame, text="Удалить цитату", command=remove_task)
btn_remove.pack(side=tk.LEFT, padx=5)


# Запуск интерфейса с текущими задачами
update_listbox()
root.mainloop()
