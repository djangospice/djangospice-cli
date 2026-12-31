from .generator import Generator


class GeneratorRegistry:
    """Central registry for Djangospice scaffold generators."""

    def __init__(self):
        self._generators = {}

    def register(self, generator: type[Generator]):
      
        if not isinstance(generator, type) or not issubclass(generator, Generator):
            raise TypeError(
                "A generator must be a class derived from Generator."
            )

        key = generator.name.strip().lower()

        if key in self._generators:
            raise ValueError(f"Generator '{key}' is already registered.")

        self._generators[key] = generator

        return generator

    def unregister(self, name: str):
        key = self.resolve(name)

        if key is None:
            return False

        self._generators.pop(key, None)

        return True

    def resolve(self, name: str):
        key = name.strip().lower()

        if key in self._generators:
            return key


    def get(self, name: str):
        key = self.resolve(name)

        if key is None:
            return None

        return self._generators.get(key)

    def all(self):
        return self._generators.copy()

    def names(self):
        return sorted(self._generators.keys())

    def generators(self):
        return self._generators.values()

    def clear(self):
        self._generators.clear()
        self._aliases.clear()


registry = GeneratorRegistry()

