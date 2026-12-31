#! /usr/bin/env python3


def greet(name: str = "James"):
    return f"Hello {name}"


def shout(name: str):
    return greet(name).upper()
