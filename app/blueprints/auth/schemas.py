from marshmallow import fields, Schema, validates, ValidationError, pre_load
from marshmallow.validate import Regexp, Length


class RegistrationSchema(Schema):
    email = fields.Email(required=True, validate=Regexp(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$"))
    username = fields.String(required=True, validate=Length(min=6, max=20))
    password = fields.String(
        required=True,
        validate=[
            Length(min=8),

            Regexp(
                r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]+$",
                error=(
                    "Password must contain at least "
                    "one uppercase letter, "
                    "one lowercase letter, "
                    "one number, "
                    "and one special character."
                )
            )
        ]
    )

    @pre_load()
    def clean_email(self, data, **kwargs):
        if "email" in data:
            data["email"] = data["email"].strip().lower()
        return data
    @validates("email")
    def validate_domain(self, value, **kwargs):
        allowed_domains = ["gmail.com", "outlook.com"]
        domain = value.split("@")[1]
        if domain not in allowed_domains:
            raise ValidationError("Only Gmail and Outlook email addresses are allowed.")
