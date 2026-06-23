class Developer:
    def code(self):
        print("Focused on Coding & Development")
        print(Developer.__dict__)
class Tester:
    def test(self):
        print("Focused on testing")
class DevopsEngineer:
    def deploy(self):
        print("Focused on Deployment")
class FullStackEngineer(Developer, Tester, DevopsEngineer):
    def manage(self):
        print("Managing")
f=FullStackEngineer()
f.code()
f.test()
f.deploy()
f.manage()
print(FullStackEngineer.__mro__)
