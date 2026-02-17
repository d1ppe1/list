#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ToDo List - консольное приложение для управления задачами
"""

import json
import os
from datetime import datetime

class TodoList:
    """Класс для управления списком задач"""
    
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()
    
    def load_tasks(self):
        """Загрузить задачи из файла"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []
        else:
            self.tasks = []
    
    def save_tasks(self):
        """Сохранить задачи в файл"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)
    
    def add_task(self, title):
        """Добавить новую задачу"""
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "completed": False,
            "created_at": datetime.now().isoformat()
        }
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def list_tasks(self):
        """Показать все задачи"""
        return self.tasks
    
    def complete_task(self, task_id):
        """Отметить задачу как выполненную"""
        for task in self.tasks:
            if task["id"] == task_id:
                task["completed"] = True
                self.save_tasks()
                return task
        return None
    
    def delete_task(self, task_id):
        """Удалить задачу"""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                deleted = self.tasks.pop(i)
                self.save_tasks()
                return deleted
        return None

def main():
    """Точка входа"""
    todo = TodoList()
    
    while True:
        print("\n" + "="*40)
        print("         TO-DO LIST МЕНЕДЖЕР")
        print("="*40)
        print("1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Отметить как выполненную")
        print("4. Удалить задачу")
        print("5. Выход")
        print("="*40)
        
        choice = input("Выберите действие (1-5): ").strip()
        
        if choice == "1":
            tasks = todo.list_tasks()
            if not tasks:
                print("\n📭 Задач пока нет")
            else:
                print("\n📋 Список задач:")
                for task in tasks:
                    status = "✅" if task["completed"] else "⏳"
                    print(f"  {task['id']}. {status} {task['title']}")
        
        elif choice == "2":
            title = input("\nВведите название задачи: ").strip()
            if title:
                task = todo.add_task(title)
                print(f"✅ Задача '{task['title']}' добавлена (ID: {task['id']})")
            else:
                print("❌ Название не может быть пустым")
        
        elif choice == "3":
            try:
                task_id = int(input("\nВведите ID задачи: "))
                task = todo.complete_task(task_id)
                if task:
                    print(f"✅ Задача '{task['title']}' отмечена как выполненная")
                else:
                    print(f"❌ Задача с ID {task_id} не найдена")
            except ValueError:
                print("❌ Введите корректный ID")
        
        elif choice == "4":
            try:
                task_id = int(input("\nВведите ID задачи: "))
                task = todo.delete_task(task_id)
                if task:
                    print(f"🗑️ Задача '{task['title']}' удалена")
                else:
                    print(f"❌ Задача с ID {task_id} не найдена")
            except ValueError:
                print("❌ Введите корректный ID")
        
        elif choice == "5":
            print("\n👋 До свидания!")
            break
        
        else:
            print("❌ Неверный выбор, попробуйте снова")

if __name__ == "__main__":
    main()