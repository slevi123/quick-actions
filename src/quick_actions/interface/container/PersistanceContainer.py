from quick_actions.interface.container.ContainerBase import ContainerBase
from quick_actions.interface.ports.PersistancePort import PersistancePort


class PersistanceContainer(ContainerBase[PersistancePort]):    
    @classmethod
    def init(cls):
        for implementation in cls.adapters():
            implementation.connect()
            implementation.load_hook()

    @classmethod
    def close(cls):
        for implementation in cls.adapters():
            implementation.persist_hook()
            implementation.close()
