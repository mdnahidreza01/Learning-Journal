# REPLICATED VERSION OF CONTEXT_MANAGER using class:
import os
from contextlib import contextmanager


class Open_File():

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, traceback):
        self.file.close()


with Open_File('sample.txt', 'w') as f:
    f.write('Testing context manager')

print(f.closed)


# REPLICATED VERSION OF CONTEXT_MANAGER using Function with Decorator:


@contextmanager
def open_file(file, mode):
    f = open(file, mode)
    yield f
    f.close()


with open_file('sample.txt', 'w') as f:
    f.write('Lorem ipsum dolor sit amet, consectetur adipiscing elit.')

print(f.closed)


# Directory Context Manager with OS:


@contextmanager
def change_dir(destination):
    try:
        cwd = os.getcwd()
        os.chdir(destination)
        yield
    finally:
        os.chdir(cwd)


with change_dir('Sample_dir_1'):
    print(os.listdir())

with change_dir('Sample_dir_2'):
    print(os.listdir())
