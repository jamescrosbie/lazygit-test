#! /usr/bin/env python3


def greet(name: str = "James"):
    return f"Hi {name}"


def shout(name: str):
    return greet(name).upper()


def wave(name: str):
    return f"👋 {name}"
