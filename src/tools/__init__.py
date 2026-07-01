import abc


class BaseTool(abc.ABC):
    name: str
    description: str

    @abc.abstractmethod
    def run(self, **kwargs) -> str:
        pass
