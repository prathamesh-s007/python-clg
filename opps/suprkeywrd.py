# use of super key word
class company:
    def get_company_name(self):
        print("in parent class company")
        return 'Google'

class emp(company):
    def info(self):
        # calling superclass method using super() function
        c_name = super().get_company_name()
        print("pratham work at",c_name)

# creating object of child class
empl = emp()
empl.info()