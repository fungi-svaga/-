#!/usr/bin/python3

from setuptools import setup, find_packages

setup(
    name='todo-list-package',
    version='1.0.0',
    packages=find_packages("."),
    scripts=["bin/task_main.py"],
    url='https://github.com/fungi-svaga/-/tree/main/todo-list-package',
    license='MIT',
    author='Зевакин Ростислав Андреевич',
    author_email='zevakin.ra@edu.spbstu.ru',
    description='Пакет для управления задачами (to-do-list) с поддержкой приоритетов и дат',
    include_package_data=True,
    install_requires=[],
)
