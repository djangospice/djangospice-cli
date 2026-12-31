from .registry import registry


def register_generator(generator):
    """Decorator for registering a generator class."""
    registry.register(generator)
