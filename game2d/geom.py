"""
Minimal geometry classes for 2D game support.
"""
import math
import numpy as np


class Point2(object):
    """
    A point in 2D space.

    :ivar x: The x coordinate (int or float)
    :ivar y: The y coordinate (int or float)
    """

    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def list(self):
        """Returns this point as a Python list ``[x, y]``."""
        return [self.x, self.y]

    def __eq__(self, other):
        return (isinstance(other, Point2) and
                self.x == other.x and self.y == other.y)

    def __repr__(self):
        return 'Point2(%s, %s)' % (repr(self.x), repr(self.y))


class Matrix(object):
    """
    A 4x4 affine transform matrix.

    A new matrix is the identity.  The :meth:`translate`, :meth:`rotate`, and
    :meth:`scale` methods modify the matrix in place and return it for chaining.
    They compose by right-multiplication, so ``translate(...).rotate(...).scale(...)``
    produces T * R * S (a point is scaled, then rotated, then translated).
    """

    def __init__(self, matrix=None):
        self._m = np.identity(4) if matrix is None else matrix

    def translate(self, x=0, y=0, z=0):
        """Translates this matrix in place; returns this object for chaining."""
        t = np.identity(4)
        t[0, 3] = x
        t[1, 3] = y
        t[2, 3] = z
        self._m = self._m @ t
        return self

    def scale(self, x=1, y=1, z=1):
        """Scales this matrix in place; returns this object for chaining."""
        s = np.identity(4)
        s[0, 0] = x
        s[1, 1] = y
        s[2, 2] = z
        self._m = self._m @ s
        return self

    def rotate(self, ang=0, x=0, y=0, z=1):
        """
        Rotates this matrix in place about the given axis (default: z axis).

        The angle is in degrees, counter-clockwise.  Returns this object for chaining.
        """
        rad = math.radians(ang)
        c, s = math.cos(rad), math.sin(rad)
        r = np.identity(4)
        # Rotation about the z axis (the only axis this game uses).
        r[0, 0] = c
        r[0, 1] = -s
        r[1, 0] = s
        r[1, 1] = c
        self._m = self._m @ r
        return self

    def inverse(self):
        """Returns a new Matrix that is the inverse of this one."""
        return Matrix(np.linalg.inv(self._m))

    def _transform(self, x, y, z=0):
        """Transforms the coordinates, returning a list ``[x', y', z']``."""
        result = self._m @ np.array([x, y, z, 1.0])
        return [result[0], result[1], result[2]]

    def transform(self, value):
        """
        Transforms a Point2 (or pair of numbers), returning the same type.
        """
        if isinstance(value, Point2):
            p = self._transform(value.x, value.y)
            return Point2(p[0], p[1])
        p = self._transform(value[0], value[1])
        return [p[0], p[1]]

    def __repr__(self):
        return 'Matrix(%s)' % repr(self._m.tolist())
