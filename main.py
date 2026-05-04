import csv
from person_class import Person

with open('phonebook_raw.csv', encoding='utf-8') as f:
    rows = csv.reader(f, delimiter=',')
    headers = next(rows)
    contacts_list = list(rows)

def get_last_first_names(contact):
    """ Функция для получения кортежа из фамилии и имени контакта. """
    return (contact[0], contact[1])

normilized_contacts = [] # Список для хранения нормализованных контактов
unique_contacts = set() # Множество для хранения уникальных фамилий и имен, чтобы избежать дублирования контактов

for contact in contacts_list:
    person = Person(*contact)
    n_person = person.normalize()
    if get_last_first_names(n_person) not in unique_contacts:
        normilized_contacts.append(n_person)
        unique_contacts.add(get_last_first_names(n_person))

with open('phonebook.csv', 'w', encoding='utf-8', newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerow(headers)
    datawriter.writerows(normilized_contacts)
