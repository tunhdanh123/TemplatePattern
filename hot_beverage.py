"""
Template Method Pattern — Hot Beverage Workshop (STARTER)
============================================================
Everything below marked "ALREADY DONE" comes straight from the video.
Everything marked "YOUR TASK" is what you need to fill in.

Run this file directly to see your beverages get made:
    python hot_beverage.py
"""

from abc import ABC, abstractmethod


# ------------------------------------------------------------------
# ALREADY DONE — the abstract base class from the video
# ------------------------------------------------------------------
class HotBeverage(ABC):

    def prepare_recipe(self):
        """This is the TEMPLATE METHOD. The order never changes."""
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        self.add_condiments()

    # Step 1 — identical for every drink, implemented once here
    def boil_water(self):
        print("Boiling water...")

    # Step 2 — each subclass must implement this
    @abstractmethod
    def brew(self):
        pass

    # Step 3 — identical for every drink, implemented once here
    def pour_in_cup(self):
        print("Pouring into cup...")

    # Step 4 — each subclass must implement this
    @abstractmethod
    def add_condiments(self):
        pass


# ------------------------------------------------------------------
# ALREADY DONE — the three subclasses from the video
# ------------------------------------------------------------------
class Coffee(HotBeverage):
    def brew(self):
        print("Dripping coffee through a filter...")

    def add_condiments(self):
        print("Adding sugar and milk...")


class Tea(HotBeverage):
    def brew(self):
        print("Steeping the tea bag in hot water...")

    def add_condiments(self):
        print("Adding a slice of lemon...")


class HotChocolate(HotBeverage):
    def brew(self):
        print("Mixing cocoa powder with hot water...")

    def add_condiments(self):
        print("Adding whipped cream and marshmallows...")


# ------------------------------------------------------------------
# YOUR TASK — Part 1: build two new subclasses
# ------------------------------------------------------------------
# 1. Create a class called Espresso.
#    - brew(): print what happens when espresso is brewed
#              (hint: forcing hot water through finely-ground coffee
#              beans under pressure)
#    - add_condiments(): espresso is usually served plain, or with a
#              twist of lemon peel — your choice, just print it
#
# class Espresso(HotBeverage):
#     def brew(self):
#         # TODO
#         pass
#
#     def add_condiments(self):
#         # TODO
#         pass


# 2. Create a class called MilkTea.
#    - brew(): steep tea AND heat milk together
#    - add_condiments(): add sugar and tapioca pearls (boba!)
#
# class MilkTea(HotBeverage):
#     def brew(self):
#         # TODO
#         pass
#
#     def add_condiments(self):
#         # TODO
#         pass


# ------------------------------------------------------------------
# YOUR TASK — Part 2 (STRETCH GOAL): add a hook method
# ------------------------------------------------------------------
# A "hook" is an optional step in the template method that subclasses
# CAN override, but don't have to. Let's add one that lets a drink
# skip condiments entirely (e.g. black coffee, plain tea).
#
# Steps:
#   a) In HotBeverage, add a new method:
#
#        def wants_condiments(self):
#            return True   # default: yes, add condiments
#
#   b) Change prepare_recipe() to check the hook before adding
#      condiments:
#
#        def prepare_recipe(self):
#            self.boil_water()
#            self.brew()
#            self.pour_in_cup()
#            if self.wants_condiments():
#                self.add_condiments()
#
#   c) In ONE of your new subclasses (or a new BlackCoffee class),
#      override wants_condiments() to return False, and try running
#      it — condiments should be skipped entirely!


# ------------------------------------------------------------------
# Runner — try it out! Uncomment your new classes below once ready.
# ------------------------------------------------------------------
if __name__ == "__main__":
    drinks = [
        Coffee(),
        Tea(),
        HotChocolate(),
        # Espresso(),
        # MilkTea(),
    ]

    for drink in drinks:
        print(f"\n--- Making a {drink.__class__.__name__} ---")
        drink.prepare_recipe()
