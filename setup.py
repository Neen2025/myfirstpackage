from setuptools import setup, find_packages

setup(
    name='Mypackage',
    version='0.1',
    packages=find_packages(exclude=['Tests*']),
    license='MIT',
    description='EDSA example python package',
    long_description=open('readme.md').read(),
    install_requires=['numpy'],
    url='https://github.com/Neen2025/Mypackage',
    author='Shaneen Dickinson',
    author_email='shaneen.dickinson@gmail.com'
)