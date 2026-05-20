from math import cos, sin, pi
import openpyscad as ops


class Custom2dShapes:

    @staticmethod
    def regular_polygon(num, r):
        """Creates a regular polygon centered at origin."""
        points = []

        for i in range(num):
            angle = i * 2 * pi / num
            points.append([r * cos(angle), r * sin(angle)])

        return ops.Polygon(points)


    @staticmethod
    def star(num, radii):
        """
        Creates a star shape.
        radii: list like [outer_radius, inner_radius]
        """
        points = []

        for i in range(num):
            angle = i * 2 * pi / num
            r = radii[i % len(radii)]
            points.append([r * cos(angle), r * sin(angle)])

        return ops.Polygon(points)



# Example usage + export


if __name__ == "__main__":

    # Create shapes
    hexagon = Custom2dShapes.regular_polygon(6, 10)
    star = Custom2dShapes.star(10, [10, 5])

    # Combine shapes into one model
    model = ops.Union()
    model.append(hexagon)
    model.append(star)

    # Export to OpenSCAD file
    model.write("output.scad")