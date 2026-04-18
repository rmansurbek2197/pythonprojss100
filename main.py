class Microservice:
    def __init__(self, name):
        self.name = name
        self.modules = []

    def add_module(self, module):
        self.modules.append(module)

    def remove_module(self, module):
        self.modules.remove(module)

    def start(self):
        for module in self.modules:
            module.start()

    def stop(self):
        for module in self.modules:
            module.stop()

class Module:
    def __init__(self, name):
        self.name = name

    def start(self):
        print(f"{self.name} started")

    def stop(self):
        print(f"{self.name} stopped")

class DatabaseModule(Module):
    def start(self):
        print("Database module started")

class AuthModule(Module):
    def start(self):
        print("Auth module started")

class UserServiceModule(Module):
    def start(self):
        print("User service module started")

microservice = Microservice("My Microservice")
database_module = DatabaseModule("Database")
auth_module = AuthModule("Auth")
user_service_module = UserServiceModule("User Service")

microservice.add_module(database_module)
microservice.add_module(auth_module)
microservice.add_module(user_service_module)

microservice.start()
microservice.stop()