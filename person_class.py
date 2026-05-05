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
        raw_parts = []
        for field in [self.lastname, self.firstname, self.surname]:
            if field and str(field).strip():
                raw_parts.append(str(field).strip())

        full_name = " ".join(raw_parts)
        words = full_name.split()

        lastname = words[0] if len(words) > 0 else ""
        firstname = words[1] if len(words) > 1 else ""
        surname = words[2] if len(words) > 2 else ""

        return (lastname, firstname, surname)

    def _normalize_organization(self):
        return self.organization.strip()

    def _normalize_position(self):
        return self.position.strip()

    def _normalize_phone(self):
        if not self.phone:
            return ''
        phone_result = str(self.phone.strip())

        strict_pattern = re.compile(r'^\+7\(\d{3}\)\d{3}-\d{2}-\d{2}$')
        if strict_pattern.fullmatch(phone_result):
            return phone_result

        phone_pattern = re.compile(
            r'(?:\+7|8)?'
            r'\s*\(?(\d{3})\)?'
            r'[\s-]*(\d{3})'
            r'[\s-]*(\d{2})'
            r'[\s-]*(\d{2})'
            r'(?:\s*\(?\s*доб\.?\s*(\d+)\s*\)?)?$'
            )
        match = phone_pattern.fullmatch(phone_result)
        if match:
            code, part1, part2, part3, ext = match.groups()
            phone_result = f"+7({code}){part1}-{part2}-{part3}"
            if ext:
                phone_result += f" доб.{ext}"
            return phone_result
        else:
            return phone_result

    def _normalize_email(self):
        return self.email.strip()

    def normalize(self):
        self.lastname, self.firstname, self.surname = self._normalize_fio()
        self.organization = self._normalize_organization()
        self.position = self._normalize_position()
        self.phone = self._normalize_phone()
        self.email = self._normalize_email()
        return [self.lastname, self.firstname, self.surname, self.organization, self.position, self.phone, self.email]

    def __str__(self):
        return f'{self.lastname}, {self.firstname}, {self.surname}, {self.organization}, {self.position}, {self.phone}, {self.email}'