import json

# 1. Імпортувати модуль для роботи з JSON. (виконано вище)

# 2. Перетворити словник {"id": 1} у JSON-рядок.
s = json.dumps({"id": 1})

# 3. Перетворити JSON-рядок '{"id": 1}' у словник Python.
d = json.loads('{"id": 1}')

# 4. Відформатувати JSON-рядок з відступами (indent=4).
s_pretty = json.dumps(d, indent=4)

# 5. Зберегти словник у файл data.json.
# json.dump(d, open("data.json", "w"))

# 6. Зчитати словник з файлу data.json.
# d = json.load(open("data.json", "r"))

# 7. Заборонити конвертацію кирилиці у коди (ensure_ascii=False).
s_ua = json.dumps({"а": 1}, ensure_ascii=False)

# 8. Відсортувати ключі словника за алфавітом при перетворенні в JSON.
s_sort = json.dumps(d, sort_keys=True)

# 9. Перетворити список [1, 2, 3] у JSON-масив.
s_lst = json.dumps([1, 2, 3])

# 10. Зловити помилку невірного JSON формату.
try:
    json.loads("bad")
except json.JSONDecodeError:
    pass