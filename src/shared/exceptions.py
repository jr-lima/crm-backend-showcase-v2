"""Domain exceptions"""


class DomainException(Exception):
    """Base domain exception"""
    def __init__(self, message: str, code: str = "DOMAIN_ERROR"):
        self.message = message
        self.code = code
        super().__init__(message)


class EntityNotFound(DomainException):
    def __init__(self, entity: str, identifier: str):
        super().__init__(f"{entity} not found: {identifier}", "ENTITY_NOT_FOUND")


class ValidationError(DomainException):
    def __init__(self, message: str):
        super().__init__(message, "VALIDATION_ERROR")


class BusinessRuleViolation(DomainException):
    def __init__(self, message: str):
        super().__init__(message, "BUSINESS_RULE_VIOLATION")


class Unauthorized(DomainException):
    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message, "UNAUTHORIZED")


class Forbidden(DomainException):
    def __init__(self, message: str = "Forbidden"):
        super().__init__(message, "FORBIDDEN")
