import csv
from person_class import Person

with open('phonebook_raw.csv', encoding='utf-8') as f:
    rows = csv.reader(f, delimiter=',')
    headers = next(rows)
    contacts_list = list(rows)

def get_last_first_names(contact):
    """ Функция для получения кортежа из фамилии и имени контакта. """
    return (contact[0], contact[1])

def merge_duplicates(contact, existing_contact):
    """ Функция для объединения информации из двух контактов, если они имеют одинаковую фамилию и имя. """
    merged_contact = []
    for new, existing in zip(contact, existing_contact):
        new = new.strip() if new is not None else ''
        existing = existing.strip() if existing is not None else ''

        merged_contact.append(new if new else existing)

    unique_values = set()
    for value in (new, existing):
        parts = [part.strip() for part in value.replace(';', ',').split(',') if part.strip()]
        unique_values.update(parts)

    merged_contact.append(', '.join(unique_values))

    return merged_contact

unique_contacts = {} # Словарь для хранения уникальных фамилий и имен, чтобы избежать дублирования контактов

for contact in contacts_list:
    person = Person(*contact)
    n_person = person.normalize()
    key = get_last_first_names(n_person)
    if key not in unique_contacts:
        unique_contacts[key] = list(n_person)
    else:
        unique_contacts[key] = merge_duplicates(n_person, unique_contacts[key])

normilized_contacts = list(unique_contacts.values())

with open('phonebook.csv', 'w', encoding='utf-8', newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerow(headers)
    datawriter.writerows(normilized_contacts)
