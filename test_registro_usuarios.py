import unittest

from registro_usuarios import validate_personal_data, validate_registration


class ValidateRegistrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.valid_data = {
            "name": "Ana Pérez",
            "email": "ana@example.com",
            "username": "anaperez",
            "role": "Estudiante",
            "interests": ["Programación"],
            "terms_accepted": True,
        }

    def test_accepts_complete_registration(self) -> None:
        self.assertIsNone(validate_registration(**self.valid_data))

    def test_validates_personal_data_before_next_step(self) -> None:
        self.assertIsNone(
            validate_personal_data(
                name="Ana Pérez",
                email="ana@example.com",
                username="anaperez",
                role="Estudiante",
            )
        )
        self.assertIn(
            "correo electrónico válido",
            validate_personal_data(
                name="Ana Pérez",
                email="invalido",
                username="anaperez",
                role="Estudiante",
            ),
        )

    def test_rejects_missing_required_field(self) -> None:
        data = dict(self.valid_data, name=" ")
        self.assertIn("Completa", validate_registration(**data))

    def test_rejects_invalid_email(self) -> None:
        data = dict(self.valid_data, email="correo-invalido")
        self.assertIn("correo electrónico válido", validate_registration(**data))

    def test_requires_an_interest_and_terms_acceptance(self) -> None:
        no_interest = dict(self.valid_data, interests=[])
        no_terms = dict(self.valid_data, terms_accepted=False)
        self.assertIn("área de interés", validate_registration(**no_interest))
        self.assertIn("aceptar los términos", validate_registration(**no_terms))


if __name__ == "__main__":
    unittest.main()
