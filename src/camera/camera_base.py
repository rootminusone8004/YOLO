from abc import ABC, abstractmethod


class CameraBase(ABC):

    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def release(self):
        pass
