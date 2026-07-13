# Role: my_own_file

Создаёт текстовый файл на управляемой машине по заданному пути с заданным содержимым.

## Входящие параметры (переменные)

| Переменная              | Описание                          | По умолчанию                  |
|-------------------------|-----------------------------------|-------------------------------|
| `my_own_file_path`      | Путь к создаваемому файлу         | `/tmp/my_ansible_file.txt`    |
| `my_own_file_content`   | Содержимое файла                  | `Hello, from my Ansible role!`|

## Пример использования

```yaml
- hosts: localhost
  roles:
    - my_own_file

# Или с переопределением переменных:
- hosts: localhost
  roles:
    - role: my_own_file
      my_own_file_path: /etc/myapp/config.ini
      my_own_file_content: |
        [database]
        host = localhost
        port = 5432
```
