class Employee:
    def work(self):
        print("Every employee works for 8 hours")
class Developer(Employee):
    def code(self):
        print("Focused on Coding & Development")
        print(Developer.__dict__)
class Tester(Employee):
    def test(self):
        print("Focused on testing")
class DevopsEngineer(Employee):
    def deploy(self):
        print("Focused on Deployment")
d=Developer()
d.work()
d.code()
t=Tester()
t.work()
t.test()
de=DevopsEngineer()
de.work()
de.deploy()



