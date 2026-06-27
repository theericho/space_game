"""
Models module for Space Invaders

This module contains the model classes for the Space Invaders game. Anything
that you interact with on the screen is model: the ship, the laser bolts, and
the aliens.

# Eric Ho
"""
from consts import *
from game2d import *


class Ship(GImage):
    """
    A class to represent the game ship.
    """
    # Attribute _hit: whether the alien has been hit by an alien bolt
    # Invariant: _hit is a bool (True or False)

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def getHit(self):
        """
        Returns whether there is a collision. If there is a collision between
        a bolt and ship, returns True, else False.
        """
        return self._hit

    def setHit(self,bolt):
        """
        Sets whether there is a collision with a bolt.

        Parameter bolt: A bolt that is being tested if there is a collision
        with the ship
        Precondition: bolt is a Bolt object
        """
        self._hit=self.collides(bolt)

    # INITIALIZER TO CREATE A NEW SHIP
    def __init__(self, x=GAME_WIDTH/2, y=SHIP_BOTTOM+SHIP_HEIGHT/2, \
    width=SHIP_WIDTH, height=SHIP_HEIGHT, source='ship.png', hit=False):
        """
        Initializes the ship.

        All the ship attributes are assigned.

        Parameter x: The starting x value of the ship
        Precondition: x is number (int or float)

        Parameter y: The starting y value of the ship
        Precondition: y is number (int or float)

        Parameter width: The width of the ship
        Precondition: width is number (int or float)

        Parameter height: The height of the ship
        Precondition: height is number (int or float)

        Parameter source: the image file of the ship
        Precondition: source is a string

        Parameter hit: whether or not the ship has been hit by a bolt yet
        Precondition: hit is a bool
        """
        super().__init__(x = x, y = y, width = width, height= height, \
        source=source, hit=hit)
        self._hit=hit

    # METHODS TO MOVE THE SHIP AND CHECK FOR COLLISIONS
    def collides(self,bolt):
        """
        Returns True if the alien bolt collides with the ship

        This method returns False if bolt was not fired by the alien.

        Parameter bolt: The laser bolt to check
        Precondition: bolt is of class Bolt
        """
        if (self.contains((bolt.left,bolt.bottom)) or self.contains((bolt.right,\
        bolt.bottom)) or self.contains((bolt.left,bolt.top)) or self.contains((\
        bolt.right,bolt.top))) and bolt._isPbolt==False:
            return True
        else:
            return False


class Alien(GImage):
    """
    A class to represent a single alien.
    """
    # Attribute _hit: whether the alien has been hit by a player bolt
    # Invariant: _hit is a bool (True or False)

    # GETTERS AND SETTERS
    def getHit(self):
        """
        Returns whether there is a collision. If there is a collision between
        a bolt and alien, returns True, else False.
        """
        return self._hit

    def setHit(self,bolt):
        """
        Sets whether there is a collision with a bolt.

        Parameter bolt: A bolt that is being tested if there is a collision
        with the alien
        Precondition: bolt is a Bolt object
        """
        self._hit=self.collides(bolt)

    # INITIALIZER TO CREATE AN ALIEN
    def __init__(self, x, y, width=ALIEN_WIDTH, height=ALIEN_HEIGHT, \
    source=ALIEN_IMAGES[0], hit=False):
        """
        Initializes the alien.

        All the alien attributes are assigned.

        Parameter x: The starting x value of the alien
        Precondition: x is number (int or float)

        Parameter y: The starting y value of the alien
        Precondition: y is number (int or float)

        Parameter width: The width of the alien
        Precondition: width is number (int or float)

        Parameter height: The height of the alien
        Precondition: height is number (int or float)

        Parameter source: the image file of the alien
        Precondition: source is a string

        Parameter hit: whether or not the alien has been hit by a bolt yet
        Precondition: hit is a bool
        """
        super().__init__(x = x, y = y, width = width, height= height, \
        source=source, hit=hit)
        self._hit=hit

    # METHOD TO CHECK FOR COLLISION 
    def collides(self,bolt):
        """
        Returns True if the player bolt collides with this alien

        This method returns False if bolt was not fired by the player.

        Parameter bolt: The laser bolt to check
        Precondition: bolt is of class Bolt
        """
        if (self.contains((bolt.left,bolt.bottom)) or self.contains((bolt.right,\
        bolt.bottom)) or self.contains((bolt.left,bolt.top)) or self.contains((\
        bolt.right,bolt.top))) and bolt._isPbolt==True:
            return True
        else:
            return False


class Bolt(GRectangle):
    """
    A class representing a laser bolt.
    """
    # INSTANCE ATTRIBUTES:
    # Attribute _velocity: the velocity in y direction
    # Invariant: _velocity is an int or float

    # LIST MORE ATTRIBUTES (AND THEIR INVARIANTS) HERE IF NECESSARY
    # Attribute _isPbolt: bool indicating if bolt is from player or not
    # Invariant: _isPbolt is a bool (True or False)

    # GETTERS AND SETTERS (ONLY ADD IF YOU NEED THEM)
    def getisPbolt(self):
        """
        Returns whether something is a player bolt.
        """
        return self._isPbolt

    # INITIALIZER TO SET THE VELOCITY
    def __init__(self,x,y,width=BOLT_WIDTH,height=BOLT_HEIGHT,fillcolor='red',\
    linecolor='red',velocity=BOLT_SPEED):
        """
        Initializes the bolt.

        All the bolt attributes are assigned.

        Parameter x: The starting x value of the bolt
        Precondition: x is number (int or float)

        Parameter y: The starting y value of the bolt
        Precondition: y is number (int or float)

        Parameter width: The width of the bolt
        Precondition: width is number (int or float)

        Parameter height: The height of the bolt
        Precondition: height is number (int or float)

        Parameter fillcolor: The inside fill color of the bolt
        Precondition: RGB or HSV object or string of the color

        Parameter linecolor: The outline color of the bolt
        Precondition: RGB or HSV object or string of the color

        Parameter velocity: velocity of the bolt
        Precondition: velocity is a number (int or float)
        """
        super().__init__(x=x,y=y,width=width,height=height,fillcolor=fillcolor,\
        linecolor=linecolor,velocity=velocity)
        self._velocity= velocity
        self._isPbolt= self.isPlayerBolt()

    def isPlayerBolt(self):
        """
        Returns whether something is a player bolt based on the y velocity

        If the bolt is a player bolt return True (the velocity is positive).
        Return False if not a player bolt (the velocity is negative).
        """
        if self._velocity>0:
            return True
        elif self._velocity<0:
            return False

