# Менеджер задач
# Задача: Создай класс `Task`, который позволяет управлять задачами (делами). У задачи должны быть 
# атрибуты: 
# desc - описание задачи, 
# dtim - срок выполнения и 
# done - (выполнено/не выполнено). 
# Реализуй функцию для 
# addtask добавления задач, 
# setdone отметки выполненных задач и 
# prntodo вывода списка текущих (не выполненных) задач.

from datetime import datetime

class Task:
    def __init__(self, desc, dtim, done=False):
        self.desc = desc
        self.done = done
        
        if isinstance(dtim, str):
            self.dtim = datetime.strptime(dtim, '%Y-%m-%d %H:%M')
        else:
            self.dtim = dtim
    
    def __str__(self):
        status = "+" if self.done else "-"
        return f"[{status}] {self.desc} (до {self.dtim.strftime('%Y-%m-%d %H:%M')})"
    
    def set_done(self):
        self.done = True
    
    def set_undone(self):
        self.done = False

class TaskManager:
    def __init__(self):
        self.tasks = []
    
    def addtask(self, desc, dtim):
        task = Task(desc, dtim)
        self.tasks.append(task)
        print(f"Задача добавлена: {task}")
        return task
    
    def setdone(self, task_index=None, desc=None):
        task = self._find_task(task_index, desc)
        if task:
            task.set_done()
            print(f"Задача отмечена как выполненная: {task}")
            return True
        return False
    
    def setundone(self, task_index=None, desc=None):
        task = self._find_task(task_index, desc)
        if task:
            task.set_undone()
            print(f"Задача отмечена как не выполненная: {task}")
            return True
        return False
    
    def prntodo(self):
        current_tasks = [task for task in self.tasks if not task.done]
        
        if not current_tasks:
            print("Нет текущих задач!")
            return
        
        print("СПИСОК ТЕКУЩИХ ЗАДАЧ:")
        
        for i, task in enumerate(current_tasks, 1):
            if task.dtim < datetime.now():
                print(f"{i}. {task}ПРОСРОЧЕНА!")
            else:
                print(f"{i}. {task}")
        
    def prnall(self):
        if not self.tasks:
            print("Нет задач!")
            return
        
        print("ВСЕ ЗАДАЧИ:")
        
        for i, task in enumerate(self.tasks, 1):
            print(f"{i}. {task}")
        
        print("="*60)
    
    def _find_task(self, task_index=None, desc=None):
        if task_index is not None:
            if 0 <= task_index < len(self.tasks):
                return self.tasks[task_index]
            else:
                print(f"Ошибка: неверный индекс задачи {task_index}")
                return None
        
        if desc:
            for task in self.tasks:
                if task.desc.lower() == desc.lower():
                    return task
            print(f"Ошибка: задача '{desc}' не найдена")
            return None
        
        print("Ошибка: укажите либо индекс задачи, либо описание")
        return None
    
    def remove_task(self, task_index=None, desc=None):
        task = self._find_task(task_index, desc)
        if task:
            self.tasks.remove(task)
            print(f"Задача удалена: {task}")
            return True
        return False

if __name__ == "__main__":
    manager = TaskManager()
    print("Добавляем задачи:")
    manager.addtask("Купить продукты", "2025-09-01 18:00")
    manager.addtask("Сделать домашнее задание", "2025-09-02 10:59")
    manager.addtask("Позвонить", "2025-08-31 11:00") 
    manager.addtask("Прочитать книгу", "2025-09-03 12:00")
    
    print("Текущие задачи:")
    manager.prntodo()
    
    print("Отмечаем задачи как выполненные:")
    manager.setdone(0) 
    manager.setdone(desc="Прочитать книгу")
    
    print("Текущие задачи после выполнения:")
    manager.prntodo()
    
    print("Все задачи:")
    manager.prnall()


#*Дополнительное задание:
# Для сети магазинов. Каждый магазин в этой сети имеет свои особенности, но также существуют общие характеристики, такие как адрес, название и ассортимент товаров. Ваша задача — создать класс `Store`, который можно будет использовать для создания различных магазинов.
# 1. Создай класс `Store`:
# -Атрибуты класса:
# - `name`: название магазина.
# - `address`: адрес магазина.
# - `items`: словарь, где ключ - название товара, а значение - его цена. Например, `{'apples': 0.5, 'bananas': 0.75}`.
# Методы класса:
# - `__init__ - конструктор, который инициализирует название и адрес, а также пустой словарь для `items`.
# -  метод для добавления товара в ассортимент.
# - метод для удаления товара из ассортимента.
# - метод для получения цены товара по его названию. Если товар отсутствует, возвращайте `None`.
# - метод для обновления цены товара.
# 2. Создай несколько объектов класса `Store`:
# Создай не менее трех различных магазинов с разными названиями, адресами и добавь в каждый из них несколько товаров.
# 3. Протестировать методы:
# Выбери один из созданных магазинов и протестируй все его методы: добавь товар, обнови цену, убери товар и запрашивай цену.
# В поле для ответа загрузи ссылку на GitHub-репозиторий, содержащий код проекта с реализацией задания.

class Store:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.items = {}  
    
    def add_item(self, item_name, price):
        if item_name in self.items:
            print(f"Товар '{item_name}' уже существует в магазине '{self.name}'")
            return False
        
        self.items[item_name] = price
        print(f"Товар '{item_name}' добавлен в магазин '{self.name}' по цене {price:.2f} руб.")
        return True
    
    def remove_item(self, item_name):
        if item_name not in self.items:
            print(f"Товар '{item_name}' не найден в магазине '{self.name}'")
            return False
        
        removed_price = self.items.pop(item_name)
        print(f"Товар '{item_name}' удален из магазина '{self.name}' (цена была {removed_price:.2f} руб.)")
        return True
    
    def get_price(self, item_name):
        price = self.items.get(item_name)
        if price is None:
            print(f"Товар '{item_name}' отсутствует в магазине '{self.name}'")
        return price
    
    def update_price(self, item_name, new_price):
        if item_name not in self.items:
            print(f"Товар '{item_name}' не найден в магазине '{self.name}'")
            return False
        
        old_price = self.items[item_name]
        self.items[item_name] = new_price
        print(f"Цена товара '{item_name}' обновлена: {old_price:.2f} → {new_price:.2f} руб.")
        return True
    
    def display_items(self):
        if not self.items:
            print(f"Магазин '{self.name}' пуст")
            return
        print(f"АССОРТИМЕНТ МАГАЗИНА: {self.name}")
        print(f"Адрес: {self.address}")
        for i, (item, price) in enumerate(self.items.items(), 1):
            print(f"{i}. {item}: {price:.2f} руб.")
    
    def __str__(self):
        return f"Магазин '{self.name}' по адресу: {self.address} (товаров: {len(self.items)})"

def create_stores():
    supermarket = Store("ФрешМаркет", "ул. Центральная, 15")
    supermarket.add_item("молоко", 85.50)
    supermarket.add_item("хлеб", 45.30)
    supermarket.add_item("яйца", 95.00)
    supermarket.add_item("сыр", 320.75)
    
    electronics_store = Store("ТехноМир", "пр. Победы, 28")
    electronics_store.add_item("смартфон", 25999.99)
    electronics_store.add_item("ноутбук", 54999.50)
    electronics_store.add_item("наушники", 4999.00)
    electronics_store.add_item("телевизор", 89999.00)
    
    clothing_store = Store("Стиль", "ул. Модная, 7")
    clothing_store.add_item("футболка", 1999.00)
    clothing_store.add_item("джинсы", 3499.50)
    clothing_store.add_item("куртка", 8999.00)
    clothing_store.add_item("обувь", 5999.00)
    
    return [supermarket, electronics_store, clothing_store]

def test_store_methods(store):
    print(f"ТЕСТИРУЕМ МАГАЗИН: {store.name}")
    
    print("\n1. Начальный ассортимент:")
    store.display_items()
    
    print("\n2. Добавляем новый товар:")
    store.add_item("новый товар", 1000.00)
    
    print("\n3. Пытаемся добавить существующий товар:")
    first_item = list(store.items.keys())[0]
    store.add_item(first_item, 500.00)
    
    print("\n4. Получаем цену существующего товара:")
    price = store.get_price(first_item)
    print(f"Цена товара '{first_item}': {price:.2f} руб.")
    
    print("\n5. Получаем цену несуществующего товара:")
    non_existent_item = "несуществующий товар"
    price = store.get_price(non_existent_item)
    print(f"Результат: {price}")
    
    print("\n6. Обновляем цену товара:")
    if len(store.items) > 1:
        second_item = list(store.items.keys())[1]
        current_price = store.get_price(second_item)
        if current_price is not None:
            store.update_price(second_item, current_price * 1.1) 
    
    print("\n7. Пытаемся обновить цену несуществующего товара:")
    store.update_price("несуществующий товар", 1000.00)
    
    print("\n8. Удаляем товар:")
    store.remove_item("новый товар")
    
    print("\n9. Пытаемся удалить несуществующий товар:")
    store.remove_item("несуществующий товар")
    
    print("\n10. Итоговый ассортимент:")
    store.display_items()
    
    print("ТЕСТИРОВАНИЕ ЗАВЕРШЕНО!")



if __name__ == "__main__":
    stores = create_stores()
    
    print("СЕТЬ МАГАЗИНОВ:")
    for store in stores:
        print(store)
    
    for store in stores:
        store.display_items()
    
    test_store_methods(stores[0])
    
    print("\n\nДОПОЛНИТЕЛЬНЫЙ ТЕСТ С МАГАЗИНОМ ЭЛЕКТРОНИКИ:")
    electronics = stores[1]
    
    laptop_price = electronics.get_price("ноутбук")
    print(f"Цена ноутбука: {laptop_price:.2f} руб.")
    
    electronics.update_price("ноутбук", laptop_price * 0.9)  
    
    electronics.add_item("планшет", 19999.00)
    
    electronics.display_items()