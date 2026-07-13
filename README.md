# Ansible Collection - darkosul18.yandex_cloud_elk

## Описание

Коллекция для создания текстового файла на управляемой машине с заданным содержимым.

## Содержание коллекции

| Элемент              | Описание                                        |
|----------------------|-------------------------------------------------|
| **Модуль**           | [my_own_module](plugins/modules/my_own_module.py) | Создаёт текстовый файл на удалённой машине       |
| **Роль**             | [my_own_file](roles/my_own_file/)               | Роль-обёртка над модулем с дефолтными параметрами |

## Быстрый старт

### Использование через playbook (роль)

```yaml
---
# run role
ansible-playbook -i "localhost," --connection=local playbooks/site.yml
```

### Переопределение переменных роли

```yaml
---
- hosts: localhost
  roles:
    - role: my_own_file
      my_own_file_path: /etc/myapp/config.ini
      my_own_file_content: |
        [database]
        host = localhost
        port = 5432
```

### Использование модуля напрямую

```yaml
---
- name: Create text file using my_own_module
  hosts: localhost
  tasks:
    - name: Create a simple text file
      darkosul18.yandex_cloud_elk.my_own_module:
        path: /tmp/hello.txt
        content: "Hello from Ansible!"
```
