class validation:
    def __init__(self,email=None):
        self.errors=[]
        self.email=email
    def validate_email(self,email):
        if '@' not in email:
            self.errors.append(f"{email} not valid")
            return False
        return True
    def validate_age(self,age):
        if age<18:
            self.errors.append(f"{age} is under the limit")
            return False
        return True
    def get_errors(self):
        return self.errors
    
    

#create instances

validator2=validation("jill@augustine")
validator2.validate_email(validator2.email)
validator2.get_errors()

validator=validation()
validator.validate_email("bad-email")
validator.validate_age(14)
validator.get_errors()

