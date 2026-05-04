import re

class Person:
    """ Класс для представления контакта в телефонной книге. """
    def __init__(self, lastname, firstname, surname, organization, position, phone, email):
        self.lastname = lastname
        self.firstname = firstname
        self.surname = surname
        self.organization = organization
        self.position = position
        self.phone = phone
        self.email = email

    def _normalize_fio(self):
        full_name = ' '.join([self.lastname, self.firstname, self.surname])
        return full_name.strip()

    def _normalize_organization(self):
        return self.organization.strip()

    def _normalize_position(self):
        return self.position.strip()

    def _normalize_phone(self):
        if not self.phone:
            return ''
        phone_pattern = re.compile(r'(?:\+7|8)?\s*\(?(\d{3})\)?[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})(\s*\(dob\.\s*(\d+)\))?')
        match = phone_pattern.match(self.phone)
        if match:
            normalized_phone = phone_pattern.sub(r'+7(\1)\2-\3-\4\5', self.phone)
        return normalized_phone

    def _normalize_email(self):
        return self.email.strip()

    def normalize(self):
        if len(self._normalize_fio().split()) < 3:
            self.lastname, self.firstname, self.surname = self._normalize_fio().split() + ['']
        else:
            self.lastname, self.firstname, self.surname = self._normalize_fio().split()
        self.organization = self._normalize_organization()
        self.position = self._normalize_position()
        self.phone = self._normalize_phone()
        self.email = self._normalize_email()
        return [self.lastname, self.firstname, self.surname, self.organization, self.position, self.phone, self.email]

    def __str__(self):
        return f'{self.lastname}, {self.firstname}, {self.surname}, {self.organization}, {self.position}, {self.phone}, {self.email}'